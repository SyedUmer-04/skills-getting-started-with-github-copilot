from fastapi.testclient import TestClient

from src.app import app

client = TestClient(app)


def test_signup_and_unregister_participant_from_activity():
    # Arrange
    activity_name = "Chess Club"
    email = "student@example.com"

    # Act - signup
    signup_response = client.post(f"/activities/{activity_name}/signup?email={email}")
    assert signup_response.status_code == 200

    # Assert signup succeeded
    activities = client.get("/activities").json()
    assert email in activities[activity_name]["participants"]

    # Act - unregister
    unregister_response = client.delete(f"/activities/{activity_name}/unregister?email={email}")

    # Assert unregister succeeded
    assert unregister_response.status_code == 200
    activities = client.get("/activities").json()
    assert email not in activities[activity_name]["participants"]
