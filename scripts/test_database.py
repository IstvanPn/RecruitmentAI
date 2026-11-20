
import tempfile

from pathlib import Path

from database.db import (
    initialize_database,
    create_candidate,
    create_opportunity,
    record_decision,
    get_database_summary,
    health_check
)


def main():

    print("\nRUNNING DATABASE TESTS")

    with tempfile.TemporaryDirectory() as temp_dir:

        test_db = Path(temp_dir) / "test_recruitment.db"

        initialize_database(test_db)

        candidate_id = create_candidate(
            full_name="Test Candidate",
            email="test@example.com",
            profile={"skills": ["Python", "AI"]},
            db_path=test_db
        )

        assert candidate_id

        opportunity_id = create_opportunity(
            company_name="Example Technology",
            role_title="AI Implementation Specialist",
            source_workflow="standard_job_hunt",
            location="Remote",
            db_path=test_db
        )

        assert opportunity_id

        decision_id = record_decision(
            entity_type="opportunity",
            entity_id=opportunity_id,
            decision="APPLY",
            decided_by="chief_agent",
            rationale="Database integration test",
            db_path=test_db
        )

        assert decision_id

        summary = get_database_summary(test_db)

        assert summary["candidates"] == 1
        assert summary["opportunities"] == 1
        assert summary["decision_log"] == 1

        result = health_check(test_db)

        assert result["status"] == "healthy"

        try:

            create_opportunity(
                company_name="Invalid Company",
                role_title="Invalid Role",
                source_workflow="invalid_workflow",
                db_path=test_db
            )

            raise AssertionError(
                "Invalid workflow was incorrectly accepted."
            )

        except ValueError:
            print("PASS: Invalid workflow rejected.")

        print("PASS: Database initialization.")
        print("PASS: Candidate creation.")
        print("PASS: Opportunity creation.")
        print("PASS: Recruitment decision logging.")
        print("PASS: Database summary.")
        print("PASS: Database health check.")
        print("PASS: Temporary test database cleaned up.")

    print("\nALL DATABASE TESTS PASSED.")


if __name__ == "__main__":
    main()
