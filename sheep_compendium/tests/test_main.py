import os
import sys

from fastapi.testclient import TestClient
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from main import app
from models.db import sheep_db

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_sheep_db():
    original_db = sheep_db.copy()
    yield
    sheep_db.clear()
    sheep_db.update(original_db)


def test_get_sheep_by_id():
    response = client.get("/sheep/1")

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Spice",
        "breed": "Gotland",
        "sex": "Female",
    }


def test_get_all_sheep():
    response = client.get("/sheep")

    assert response.status_code == 200
    assert response.json() == [
        {
            "id": 1,
            "name": "Spice",
            "breed": "Gotland",
            "sex": "Female",
        },
        {
            "id": 2,
            "name": "Esther",
            "breed": "Border Leicester",
            "sex": "Female",
        },
    ]


def test_add_sheep():
    response = client.post(
        "/sheep",
        json={
            "id": 3,
            "name": "Daisy",
            "breed": "Suffolk",
            "sex": "Female",
        },
    )

    assert response.status_code == 201
    assert response.json() == {
        "id": 3,
        "name": "Daisy",
        "breed": "Suffolk",
        "sex": "Female",
    }


def test_update_sheep():
    response = client.put(
        "/sheep/1",
        json={
            "id": 1,
            "name": "Spice",
            "breed": "Gotland",
            "sex": "Male",
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Spice",
        "breed": "Gotland",
        "sex": "Male",
    }


def test_delete_sheep():
    response = client.delete("/sheep/2")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Sheep deleted successfully",
        "sheep": {
            "id": 2,
            "name": "Esther",
            "breed": "Border Leicester",
            "sex": "Female",
        },
    }

    deleted_sheep_response = client.get("/sheep/2")
    assert deleted_sheep_response.status_code == 404
