from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_openapi_contains_storage_endpoints() -> None:
    response = client.get("/openapi.json")
    assert response.status_code == 200
    paths = response.json()["paths"]
    assert "/students" in paths
    assert "/professors" in paths
    assert "/startups" in paths
    assert "/files" in paths
    assert "/files/{file_id}/download" in paths


def test_user_management_is_not_exposed() -> None:
    paths = client.get("/openapi.json").json()["paths"]
    assert "/users" not in paths
    assert "/roles" not in paths


def test_student_input_validation() -> None:
    response = client.post(
        "/students",
        json={
            "user_id": 0,
            "university_name": "",
            "student_number": 0,
            "field_of_study": "",
            "educational_level": "",
        },
    )
    assert response.status_code == 422
