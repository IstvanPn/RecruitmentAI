
from __future__ import annotations

import json
from typing import Any

from database.db import (
    database_session,
    generate_id,
    serialize,
    utc_now,
)


def _require_text(value: str, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} is required.")
    return value.strip()


def _decode_row(row: Any) -> dict | None:
    if row is None:
        return None

    result = dict(row)

    for key, value in list(result.items()):
        if key.endswith("_json") and isinstance(value, str):
            try:
                result[key.removesuffix("_json")] = json.loads(value)
            except json.JSONDecodeError:
                pass

    return result


def _audit(
    connection,
    actor_id: str,
    action: str,
    entity_type: str,
    entity_id: str | None,
    event_data: dict | None = None,
) -> str:
    event_id = generate_id()

    connection.execute(
        """
        INSERT INTO audit_events (
            event_id, actor_id, action, entity_type,
            entity_id, event_data_json, created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            event_id,
            actor_id,
            action,
            entity_type,
            entity_id,
            serialize(event_data or {}),
            utc_now(),
        ),
    )

    return event_id


def get_candidate(candidate_id: str, db_path=None) -> dict | None:
    with database_session(db_path) as connection:
        row = connection.execute(
            "SELECT * FROM candidates WHERE candidate_id = ?",
            (candidate_id,),
        ).fetchone()

    return _decode_row(row)


def list_candidates(limit: int = 100, db_path=None) -> list[dict]:
    if not 1 <= limit <= 1000:
        raise ValueError("Limit must be between 1 and 1000.")

    with database_session(db_path) as connection:
        rows = connection.execute(
            """
            SELECT * FROM candidates
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()

    return [_decode_row(row) for row in rows]


def get_opportunity(
    opportunity_id: str,
    db_path=None,
) -> dict | None:
    with database_session(db_path) as connection:
        row = connection.execute(
            """
            SELECT * FROM opportunities
            WHERE opportunity_id = ?
            """,
            (opportunity_id,),
        ).fetchone()

    return _decode_row(row)


def list_opportunities(
    status: str | None = None,
    source_workflow: str | None = None,
    limit: int = 100,
    db_path=None,
) -> list[dict]:
    if not 1 <= limit <= 1000:
        raise ValueError("Limit must be between 1 and 1000.")

    conditions = []
    parameters = []

    if status:
        conditions.append("status = ?")
        parameters.append(status.strip())

    if source_workflow:
        conditions.append("source_workflow = ?")
        parameters.append(source_workflow.strip())

    where_clause = (
        "WHERE " + " AND ".join(conditions)
        if conditions else ""
    )

    parameters.append(limit)

    with database_session(db_path) as connection:
        rows = connection.execute(
            f"""
            SELECT * FROM opportunities
            {where_clause}
            ORDER BY created_at DESC
            LIMIT ?
            """,
            parameters,
        ).fetchall()

    return [_decode_row(row) for row in rows]


def record_opportunity_assessment(
    opportunity_id: str,
    agent_id: str,
    assessment: dict,
    fit_score: float | None = None,
    recommendation: str | None = None,
    confidence: float | None = None,
    db_path=None,
) -> str:
    _require_text(agent_id, "Agent ID")

    if not isinstance(assessment, dict):
        raise ValueError("Assessment must be a dictionary.")

    if recommendation is not None:
        recommendation = recommendation.upper()
        if recommendation not in {"APPLY", "HOLD", "SKIP"}:
            raise ValueError("Invalid assessment recommendation.")

    assessment_id = generate_id()

    with database_session(db_path) as connection:
        exists = connection.execute(
            """
            SELECT 1 FROM opportunities
            WHERE opportunity_id = ?
            """,
            (opportunity_id,),
        ).fetchone()

        if not exists:
            raise ValueError("Opportunity does not exist.")

        connection.execute(
            """
            INSERT INTO opportunity_assessments (
                assessment_id, opportunity_id, agent_id,
                fit_score, recommendation, confidence,
                assessment_json, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                assessment_id,
                opportunity_id,
                agent_id,
                fit_score,
                recommendation,
                confidence,
                serialize(assessment),
                utc_now(),
            ),
        )

        _audit(
            connection,
            agent_id,
            "opportunity_assessment_recorded",
            "opportunity",
            opportunity_id,
            {"assessment_id": assessment_id},
        )

    return assessment_id


def record_recruiter_assessment(
    opportunity_id: str,
    agent_id: str,
    assessment: dict,
    interview_likelihood: float | None = None,
    screening_risks: dict | None = None,
    db_path=None,
) -> str:
    _require_text(agent_id, "Agent ID")

    if not isinstance(assessment, dict):
        raise ValueError("Assessment must be a dictionary.")

    if screening_risks is not None and not isinstance(
        screening_risks, dict
    ):
        raise ValueError("Screening risks must be a dictionary.")

    assessment_id = generate_id()

    with database_session(db_path) as connection:
        exists = connection.execute(
            """
            SELECT 1 FROM opportunities
            WHERE opportunity_id = ?
            """,
            (opportunity_id,),
        ).fetchone()

        if not exists:
            raise ValueError("Opportunity does not exist.")

        connection.execute(
            """
            INSERT INTO recruiter_assessments (
                assessment_id, opportunity_id, agent_id,
                interview_likelihood, screening_risks_json,
                assessment_json, created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                assessment_id,
                opportunity_id,
                agent_id,
                interview_likelihood,
                serialize(screening_risks or {}),
                serialize(assessment),
                utc_now(),
            ),
        )

        _audit(
            connection,
            agent_id,
            "recruiter_assessment_recorded",
            "opportunity",
            opportunity_id,
            {"assessment_id": assessment_id},
        )

    return assessment_id


def prepare_application(
    candidate_id: str,
    opportunity_id: str,
    decision_id: str,
    db_path=None,
) -> str:
    """
    Creates an application in PREPARATION status.

    Requires a previously recorded APPLY decision for
    the same opportunity. Does not submit the application.
    """
    application_id = generate_id()
    timestamp = utc_now()

    with database_session(db_path) as connection:
        candidate = connection.execute(
            """
            SELECT 1 FROM candidates WHERE candidate_id = ?
            """,
            (candidate_id,),
        ).fetchone()

        if not candidate:
            raise ValueError("Candidate does not exist.")

        opportunity = connection.execute(
            """
            SELECT 1 FROM opportunities
            WHERE opportunity_id = ?
            """,
            (opportunity_id,),
        ).fetchone()

        if not opportunity:
            raise ValueError("Opportunity does not exist.")

        decision = connection.execute(
            """
            SELECT decision, entity_type, entity_id
            FROM decision_log
            WHERE decision_id = ?
            """,
            (decision_id,),
        ).fetchone()

        if not decision:
            raise ValueError("Recruitment decision does not exist.")

        if (
            decision["decision"] != "APPLY"
            or decision["entity_type"] != "opportunity"
            or decision["entity_id"] != opportunity_id
        ):
            raise ValueError(
                "Application preparation requires an APPLY "
                "decision for this exact opportunity."
            )

        connection.execute(
            """
            INSERT INTO applications (
                application_id, candidate_id, opportunity_id,
                status, chief_decision, owner_approval_status,
                materials_json, created_at, updated_at
            )
            VALUES (?, ?, ?, 'PREPARATION', 'APPLY',
                    'NOT_REQUESTED', '{}', ?, ?)
            """,
            (
                application_id,
                candidate_id,
                opportunity_id,
                timestamp,
                timestamp,
            ),
        )

        _audit(
            connection,
            "application_service",
            "application_prepared",
            "application",
            application_id,
            {
                "candidate_id": candidate_id,
                "opportunity_id": opportunity_id,
                "decision_id": decision_id,
                "external_submission": False,
            },
        )

    return application_id


def get_application(
    application_id: str,
    db_path=None,
) -> dict | None:
    with database_session(db_path) as connection:
        row = connection.execute(
            """
            SELECT
                applications.*,
                candidates.full_name,
                candidates.email,
                opportunities.company_name,
                opportunities.role_title,
                opportunities.job_url
            FROM applications
            JOIN candidates
                ON candidates.candidate_id = applications.candidate_id
            JOIN opportunities
                ON opportunities.opportunity_id =
                   applications.opportunity_id
            WHERE applications.application_id = ?
            """,
            (application_id,),
        ).fetchone()

    return _decode_row(row)


def request_owner_approval(
    application_id: str,
    approval_scope: str,
    db_path=None,
) -> str:
    """
    Records a pending, application-specific approval request.
    This function does not approve or submit anything.
    """
    approval_scope = _require_text(
        approval_scope, "Approval scope"
    )

    restricted_phrases = (
        "all applications",
        "every application",
        "blanket approval",
        "future applications",
    )

    if any(
        phrase in approval_scope.lower()
        for phrase in restricted_phrases
    ):
        raise ValueError(
            "Approval must be limited to one specific application."
        )

    approval_id = generate_id()

    with database_session(db_path) as connection:
        application = connection.execute(
            """
            SELECT application_id
            FROM applications
            WHERE application_id = ?
            """,
            (application_id,),
        ).fetchone()

        if not application:
            raise ValueError("Application does not exist.")

        connection.execute(
            """
            INSERT INTO owner_approvals (
                approval_id, application_id, approval_status,
                approval_scope, created_at
            )
            VALUES (?, ?, 'PENDING', ?, ?)
            """,
            (
                approval_id,
                application_id,
                approval_scope,
                utc_now(),
            ),
        )

        connection.execute(
            """
            UPDATE applications
            SET owner_approval_status = 'PENDING',
                updated_at = ?
            WHERE application_id = ?
            """,
            (utc_now(), application_id),
        )

        _audit(
            connection,
            "application_service",
            "owner_approval_requested",
            "application",
            application_id,
            {
                "approval_id": approval_id,
                "approval_scope": approval_scope,
            },
        )

    return approval_id


def record_interview(
    application_id: str,
    interview_stage: str,
    interview_date: str | None = None,
    preparation: dict | None = None,
    db_path=None,
) -> str:
    interview_stage = _require_text(
        interview_stage, "Interview stage"
    )

    if preparation is not None and not isinstance(
        preparation, dict
    ):
        raise ValueError("Preparation must be a dictionary.")

    interview_id = generate_id()

    with database_session(db_path) as connection:
        exists = connection.execute(
            """
            SELECT 1 FROM applications
            WHERE application_id = ?
            """,
            (application_id,),
        ).fetchone()

        if not exists:
            raise ValueError("Application does not exist.")

        connection.execute(
            """
            INSERT INTO interviews (
                interview_id, application_id, interview_date,
                interview_stage, preparation_json,
                feedback_json, created_at
            )
            VALUES (?, ?, ?, ?, ?, '{}', ?)
            """,
            (
                interview_id,
                application_id,
                interview_date,
                interview_stage,
                serialize(preparation or {}),
                utc_now(),
            ),
        )

        _audit(
            connection,
            "interview_service",
            "interview_recorded",
            "application",
            application_id,
            {"interview_id": interview_id},
        )

    return interview_id


def record_outcome(
    application_id: str,
    outcome_status: str,
    outcome_reason: str | None = None,
    evidence: dict | None = None,
    db_path=None,
) -> str:
    outcome_status = _require_text(
        outcome_status, "Outcome status"
    )

    if evidence is not None and not isinstance(evidence, dict):
        raise ValueError("Outcome evidence must be a dictionary.")

    outcome_id = generate_id()

    with database_session(db_path) as connection:
        exists = connection.execute(
            """
            SELECT 1 FROM applications
            WHERE application_id = ?
            """,
            (application_id,),
        ).fetchone()

        if not exists:
            raise ValueError("Application does not exist.")

        connection.execute(
            """
            INSERT INTO outcomes (
                outcome_id, application_id, outcome_status,
                outcome_reason, evidence_json, recorded_at
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                outcome_id,
                application_id,
                outcome_status,
                outcome_reason,
                serialize(evidence or {}),
                utc_now(),
            ),
        )

        _audit(
            connection,
            "outcomes_service",
            "application_outcome_recorded",
            "application",
            application_id,
            {"outcome_id": outcome_id},
        )

    return outcome_id