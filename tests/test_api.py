from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to Smart Expense Tracker API"
    }


def test_add_expense():
    response = client.post(
        "/expenses",
        json={
            "id": 1,
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-07-31"
        }
    )

    assert response.status_code == 200

    assert response.json()["message"] == "Expense Added Successfully"


def test_get_expenses():
    response = client.get("/expenses")

    assert response.status_code == 200

    expenses = response.json()

    assert len(expenses) >= 1


def test_filter_by_category():
    response = client.get("/expenses/category/Food")

    assert response.status_code == 200

    expenses = response.json()

    for expense in expenses:
        assert expense["category"] == "Food"


def test_total_expenses():
    response = client.get("/expenses/total")

    assert response.status_code == 200

    data = response.json()

    assert "total_expense" in data


def test_delete_expense():
    response = client.delete("/expenses/1")

    assert response.status_code == 200

    assert response.json()["message"] == "Expense deleted successfully"