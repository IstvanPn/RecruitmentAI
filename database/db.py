
from __future__ import annotations

import json
import os
import sqlite3
import uuid

from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator


BASE_DIR = Path(__file__).resolve().parent.parent

DEFAULT_DATABASE_PATH = BASE_DIR / "data" / "recruitment.db"

DATABASE_PATH = Path(
    os.getenv("RECRUITMENT_DB_PATH", str(DEFAULT_DATABASE_PATH))
)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def generate_id() -> str:
    return str(uuid.uuid4())


def serialize(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False)


def get_connection(
    db_path: Path | str | None = None
) -> sqlite3.Connection:

    path = Path(db_path) if db_path else DATABASE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(
        str(path),
        timeout=30
    )

    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA busy_timeout = 30000")

    return connection


@contextmanager
def database_session(
    db_path: Path | str | None = None
) -> Iterator[sqlite3.Connection]:

    connection = get_connection(db_path)

    try:
        yield connection
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


SCHEMA = """

CREATE TABLE IF NOT EXISTS schema_migrations (
    version INTEGER PRIMARY KEY,
    description TEXT NOT NULL,
    applied_at TEXT NOT NULL
);


CREATE TABLE IF NOT EXISTS candidates (
    candidate_id TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    email TEXT,
    profile_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);


CREATE TABLE IF NOT EXISTS opportunities (
    opportunity_id TEXT PRIMARY KEY,
    source_workflow TEXT NOT NULL,
    company_name TEXT NOT NULL,
    role_title TEXT NOT NULL,
    location TEXT,
    job_url TEXT,
    salary_min REAL,
    salary_max REAL,
    salary_currency TEXT DEFAULT 'ZAR',
    employment_type TEXT,
    description TEXT,
    status TEXT NOT NULL DEFAULT 'NEW',
    evidence_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);


CREATE TABLE IF NOT EXISTS opportunity_assessments (
    assessment_id TEXT PRIMARY KEY,
    opportunity_id TEXT NOT NULL,
    agent_id TEXT NOT NULL,
    fit_score REAL,
    recommendation TEXT,
    confidence REAL,
    assessment_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,

    FOREIGN KEY (opportunity_id)
        REFERENCES opportunities(opportunity_id)
        ON DELETE CASCADE
);


CREATE TABLE IF NOT EXISTS recruiter_assessments (
    assessment_id TEXT PRIMARY KEY,
    opportunity_id TEXT NOT NULL,
    agent_id TEXT NOT NULL,
    interview_likelihood REAL,
    screening_risks_json TEXT NOT NULL DEFAULT '{}',
    assessment_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,

    FOREIGN KEY (opportunity_id)
        REFERENCES opportunities(opportunity_id)
        ON DELETE CASCADE
);


CREATE TABLE IF NOT EXISTS applications (
    application_id TEXT PRIMARY KEY,
    candidate_id TEXT NOT NULL,
    opportunity_id TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'PREPARATION',
    chief_decision TEXT,
    owner_approval_status TEXT NOT NULL DEFAULT 'NOT_REQUESTED',
    submitted_at TEXT,
    submission_evidence TEXT,
    materials_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,

    FOREIGN KEY (candidate_id)
        REFERENCES candidates(candidate_id),

    FOREIGN KEY (opportunity_id)
        REFERENCES opportunities(opportunity_id)
);


CREATE TABLE IF NOT EXISTS interviews (
    interview_id TEXT PRIMARY KEY,
    application_id TEXT NOT NULL,
    interview_date TEXT,
    interview_stage TEXT,
    preparation_json TEXT NOT NULL DEFAULT '{}',
    feedback_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL,

    FOREIGN KEY (application_id)
        REFERENCES applications(application_id)
        ON DELETE CASCADE
);


CREATE TABLE IF NOT EXISTS outcomes (
    outcome_id TEXT PRIMARY KEY,
    application_id TEXT NOT NULL,
    outcome_status TEXT NOT NULL,
    outcome_reason TEXT,
    evidence_json TEXT NOT NULL DEFAULT '{}',
    recorded_at TEXT NOT NULL,

    FOREIGN KEY (application_id)
        REFERENCES applications(application_id)
        ON DELETE CASCADE
);


CREATE TABLE IF NOT EXISTS agent_memory (
    memory_id TEXT PRIMARY KEY,
    agent_id TEXT NOT NULL,
    memory_key TEXT NOT NULL,
    memory_value_json TEXT NOT NULL,
    source TEXT,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,

    UNIQUE(agent_id, memory_key)
);


CREATE TABLE IF NOT EXISTS decision_log (
    decision_id TEXT PRIMARY KEY,
    entity_type TEXT NOT NULL,
    entity_id TEXT NOT NULL,
    decision TEXT NOT NULL,
    decided_by TEXT NOT NULL,
    rationale TEXT,
    evidence_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL
);


CREATE TABLE IF NOT EXISTS owner_approvals (
    approval_id TEXT PRIMARY KEY,
    application_id TEXT NOT NULL,
    approval_status TEXT NOT NULL DEFAULT 'PENDING',
    approved_by TEXT,
    approval_scope TEXT NOT NULL,
    approved_at TEXT,
    created_at TEXT NOT NULL,

    FOREIGN KEY (application_id)
        REFERENCES applications(application_id)
        ON DELETE CASCADE
);


CREATE TABLE IF NOT EXISTS audit_events (
    event_id TEXT PRIMARY KEY,
    actor_id TEXT NOT NULL,
    action TEXT NOT NULL,
    entity_type TEXT NOT NULL,
    entity_id TEXT,
    event_data_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL
);


CREATE INDEX IF NOT EXISTS idx_opportunities_status
ON opportunities(status);


CREATE INDEX IF NOT EXISTS idx_opportunities_company
ON opportunities(company_name);


CREATE INDEX IF NOT EXISTS idx_applications_status
ON applications(status);


CREATE INDEX IF NOT EXISTS idx_applications_candidate
ON applications(candidate_id);


CREATE INDEX IF NOT EXISTS idx_assessments_opportunity
ON opportunity_assessments(opportunity_id);


CREATE INDEX IF NOT EXISTS idx_outcomes_application
ON outcomes(application_id);


CREATE INDEX IF NOT EXISTS idx_memory_agent
ON agent_memory(agent_id);


CREATE INDEX IF NOT EXISTS idx_decisions_entity
ON decision_log(entity_type, entity_id);

"""


def initialize_database(
    db_path: Path | str | None = None
) -> None:

    with database_session(db_path) as connection:

        connection.execute("PRAGMA journal_mode = WAL")

        connection.executescript(SCHEMA)

        connection.execute(
            """
            INSERT OR IGNORE INTO schema_migrations
            (version, description, applied_at)
            VALUES (?, ?, ?)
            """,
            (
                1,
                "Initial recruitment company database",
                utc_now()
            )
        )


def create_candidate(
    full_name: str,
    email: str | None = None,
    profile: dict | None = None,
    db_path: Path | str | None = None
) -> str:

    candidate_id = generate_id()
    timestamp = utc_now()

    with database_session(db_path) as connection:

        connection.execute(
            """
            INSERT INTO candidates (
                candidate_id,
                full_name,
                email,
                profile_json,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                candidate_id,
                full_name,
                email,
                serialize(profile or {}),
                timestamp,
                timestamp
            )
        )

    return candidate_id


def create_opportunity(
    company_name: str,
    role_title: str,
    source_workflow: str,
    location: str | None = None,
    job_url: str | None = None,
    description: str | None = None,
    evidence: dict | None = None,
    db_path: Path | str | None = None
) -> str:

    allowed_workflows = {
        "standard_job_hunt",
        "direct_to_company_intelligence",
        "venture_lab_discovery"
    }

    if source_workflow not in allowed_workflows:
        raise ValueError("Invalid source workflow.")

    opportunity_id = generate_id()
    timestamp = utc_now()

    with database_session(db_path) as connection:

        connection.execute(
            """
            INSERT INTO opportunities (
                opportunity_id,
                source_workflow,
                company_name,
                role_title,
                location,
                job_url,
                description,
                evidence_json,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                opportunity_id,
                source_workflow,
                company_name,
                role_title,
                location,
                job_url,
                description,
                serialize(evidence or {}),
                timestamp,
                timestamp
            )
        )

    return opportunity_id


def record_decision(
    entity_type: str,
    entity_id: str,
    decision: str,
    decided_by: str,
    rationale: str | None = None,
    evidence: dict | None = None,
    db_path: Path | str | None = None
) -> str:

    allowed_decisions = {"APPLY", "HOLD", "SKIP"}

    if decision not in allowed_decisions:
        raise ValueError("Invalid recruitment decision.")

    decision_id = generate_id()

    with database_session(db_path) as connection:

        connection.execute(
            """
            INSERT INTO decision_log (
                decision_id,
                entity_type,
                entity_id,
                decision,
                decided_by,
                rationale,
                evidence_json,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                decision_id,
                entity_type,
                entity_id,
                decision,
                decided_by,
                rationale,
                serialize(evidence or {}),
                utc_now()
            )
        )

    return decision_id


def get_database_summary(
    db_path: Path | str | None = None
) -> dict:

    tables = [
        "candidates",
        "opportunities",
        "opportunity_assessments",
        "recruiter_assessments",
        "applications",
        "interviews",
        "outcomes",
        "agent_memory",
        "decision_log",
        "owner_approvals",
        "audit_events"
    ]

    summary = {}

    with database_session(db_path) as connection:

        for table in tables:

            result = connection.execute(
                f"SELECT COUNT(*) AS total FROM {table}"
            ).fetchone()

            summary[table] = result["total"]

        version = connection.execute(
            "SELECT MAX(version) AS version FROM schema_migrations"
        ).fetchone()

        summary["schema_version"] = version["version"]

    return summary


def health_check(
    db_path: Path | str | None = None
) -> dict:

    try:
        initialize_database(db_path)

        summary = get_database_summary(db_path)

        return {
            "status": "healthy",
            "database": "SQLite",
            "summary": summary
        }

    except Exception as error:

        return {
            "status": "error",
            "message": str(error)
        }