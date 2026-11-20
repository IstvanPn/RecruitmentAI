
import tempfile

from pathlib import Path

from database.db import (
    initialize_database,
    create_candidate,
    create_opportunity,
    record_decision,
    get_database_summary,
)

from database.repositories import (
    get_candidate,
    get_opportunity,
    list_candidates,
    list_opportunities,
    record_opportunity_assessment,
    record_recruiter_assessment,
    prepare_application,
    get_application,
    request_owner_approval,
    record_interview,
    record_outcome,
)


def main():
    print("\nRUNNING PHASE 4.2 REPOSITORY TESTS")

    with tempfile.TemporaryDirectory() as temp_dir:
        test_db = Path(temp_dir) / "repository_test.db"

        initialize_database(test_db)

        candidate_id = create_candidate(
            full_name="Repository Test Candidate",
            email="repository@example.com",
            profile={"skills": ["Python", "Recruitment"]},
            db_path=test_db,
        )

        opportunity_id = create_opportunity(
            company_name="Repository Test Company",
            role_title="AI Implementation Specialist",
            source_workflow="standard_job_hunt",
            location="Remote",
            evidence={"source": "test"},
            db_path=test_db,
        )

        assert get_candidate(candidate_id, test_db)["full_name"] == (
            "Repository Test Candidate"
        )
        assert len(list_candidates(db_path=test_db)) == 1
        print("PASS: Candidate retrieval.")

        opportunity = get_opportunity(opportunity_id, test_db)
        assert opportunity["company_name"] == "Repository Test Company"
        assert opportunity["evidence"] == {"source": "test"}

        filtered = list_opportunities(
            source_workflow="standard_job_hunt",
            db_path=test_db,
        )
        assert len(filtered) == 1
        print("PASS: Opportunity retrieval and filtering.")

        assessment_id = record_opportunity_assessment(
            opportunity_id=opportunity_id,
            agent_id="opportunity_analyst",
            assessment={"summary": "Strong technical alignment"},
            fit_score=82,
            recommendation="APPLY",
            confidence=0.8,
            db_path=test_db,
        )
        assert assessment_id
        print("PASS: Opportunity assessment recording.")

        recruiter_id = record_recruiter_assessment(
            opportunity_id=opportunity_id,
            agent_id="recruiter_analyst",
            assessment={"summary": "Relevant experience"},
            interview_likelihood=0.7,
            screening_risks={"experience": "Requires review"},
            db_path=test_db,
        )
        assert recruiter_id
        print("PASS: Recruiter assessment recording.")

        invalid_application_rejected = False

        try:
            prepare_application(
                candidate_id,
                opportunity_id,
                "nonexistent-decision",
                db_path=test_db,
            )
        except ValueError:
            invalid_application_rejected = True

        assert invalid_application_rejected
        print("PASS: Application blocked without an APPLY decision.")

        decision_id = record_decision(
            entity_type="opportunity",
            entity_id=opportunity_id,
            decision="APPLY",
            decided_by="chief_agent",
            rationale="Test decision",
            db_path=test_db,
        )

        application_id = prepare_application(
            candidate_id,
            opportunity_id,
            decision_id,
            db_path=test_db,
        )

        application = get_application(application_id, test_db)

        assert application["status"] == "PREPARATION"
        assert application["chief_decision"] == "APPLY"
        assert application["company_name"] == "Repository Test Company"
        print("PASS: Application preparation linked to APPLY decision.")

        invalid_scope_rejected = False

        try:
            request_owner_approval(
                application_id,
                "Blanket approval for all applications",
                db_path=test_db,
            )
        except ValueError:
            invalid_scope_rejected = True

        assert invalid_scope_rejected
        print("PASS: Blanket approval request rejected.")

        approval_id = request_owner_approval(
            application_id,
            "Submit this application to Repository Test Company "
            "for AI Implementation Specialist",
            db_path=test_db,
        )

        assert approval_id

        application = get_application(application_id, test_db)
        assert application["owner_approval_status"] == "PENDING"
        assert application["submitted_at"] is None
        print("PASS: Individual owner approval remains pending.")

        interview_id = record_interview(
            application_id=application_id,
            interview_stage="Initial interview",
            preparation={"topics": ["Python", "Implementation"]},
            db_path=test_db,
        )
        assert interview_id
        print("PASS: Interview recording.")

        outcome_id = record_outcome(
            application_id=application_id,
            outcome_status="PENDING",
            outcome_reason="Test outcome record",
            evidence={"source": "test"},
            db_path=test_db,
        )
        assert outcome_id
        print("PASS: Outcome recording.")

        summary = get_database_summary(test_db)

        assert summary["candidates"] == 1
        assert summary["opportunities"] == 1
        assert summary["opportunity_assessments"] == 1
        assert summary["recruiter_assessments"] == 1
        assert summary["applications"] == 1
        assert summary["owner_approvals"] == 1
        assert summary["interviews"] == 1
        assert summary["outcomes"] == 1
        assert summary["audit_events"] >= 6

        print("PASS: Database relationships and audit events.")
        print("PASS: Temporary test database cleaned up.")

    print("\nALL PHASE 4.2 TESTS PASSED.")


if __name__ == "__main__":
    main()
