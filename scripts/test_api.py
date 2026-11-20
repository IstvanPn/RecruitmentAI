
from fastapi.testclient import TestClient

from api.main import app
from database.db import initialize_database


def main():

    print("\nRUNNING API TESTS")

    initialize_database()

    client = TestClient(app)

    # Test 1: Root endpoint
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "operational"

    print("PASS: API root endpoint.")

    # Test 2: Health endpoint
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

    print("PASS: API health endpoint.")

    # Test 3: System status
    response = client.get("/api/v1/system/status")

    assert response.status_code == 200

    data = response.json()

    assert data["database_status"] == "healthy"
    assert data["agent_execution"] == "not_yet_activated"

    print("PASS: System status endpoint.")

    # Test 4: API documentation
    response = client.get("/docs")

    assert response.status_code == 200

    print("PASS: Interactive API documentation.")

    # Test 5: Invalid endpoint
    response = client.get("/invalid-endpoint")

    assert response.status_code == 404

    print("PASS: Invalid endpoint rejected.")

    print("\nALL API TESTS PASSED.")


if __name__ == "__main__":
    main()
