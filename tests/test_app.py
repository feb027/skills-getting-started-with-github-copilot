from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)


def test_get_activities():
    response = client.get("/activities")
    assert response.status_code == 200
    data = response.json()
    assert "Chess Club" in data
    assert "Robotics Club" in data


def test_signup_and_duplicate_rejected():
    email = "teststudent@mergington.edu"
    res1 = client.post(f"/activities/Chess Club/signup?email={email}")
    assert res1.status_code == 200

    res2 = client.post(f"/activities/Chess Club/signup?email={email}")
    assert res2.status_code == 400

    res3 = client.delete(f"/activities/Chess Club/unregister?email={email}")
    assert res3.status_code == 200
