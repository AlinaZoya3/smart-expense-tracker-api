from fastapi import APIRouter
from src.models import Expense
from src.storage import expenses

router = APIRouter()


@router.get("/")
def home():
    return {"message": "Welcome to Smart Expense Tracker API"}


@router.post("/expenses")
def add_expense(expense: Expense):
    expenses.append(expense)
    return {
        "message": "Expense Added Successfully",
        "expense": expense
    }


@router.get("/expenses")
def get_expenses():
    return expenses


@router.get("/expenses/category/{category}")
def get_expenses_by_category(category: str):
    filtered = []

    for expense in expenses:
        if expense.category.lower() == category.lower():
            filtered.append(expense)

    return filtered


@router.get("/expenses/total")
def get_total_expenses():
    total = 0

    for expense in expenses:
        total += expense.amount

    return {"total_expense": total}


@router.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    for expense in expenses:
        if expense.id == expense_id:
            expenses.remove(expense)
            return {"message": "Expense deleted successfully"}

    return {"message": "Expense not found"}