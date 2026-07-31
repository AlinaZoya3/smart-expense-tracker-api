# Smart Expense Tracker API

## Overview

The Smart Expense Tracker API is a RESTful web service built using **FastAPI** that allows users to manage personal expenses. It supports adding, viewing, filtering, calculating total expenses, and deleting expense records.

---

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Delete an expense
- Automated API testing using Pytest
- Interactive API documentation using Swagger UI

---

## Tech Stack

- Python 3.13
- FastAPI
- Uvicorn
- Pydantic
- Pytest
- HTTPX

---

## Project Structure

```
smart-expense-tracker-api/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── routes.py
│   ├── models.py
│   └── storage.py
│
├── tests/
│   └── test_api.py
│
├── requirements.txt
├── README.md
├── AI_NOTES.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/AlinaZoya3/smart-expense-tracker-api.git
```

Navigate to the project:

```bash
cd smart-expense-tracker-api
```

Create a virtual environment:

### Windows

```bash
python -m venv .venv
```

Activate the virtual environment:

```bash
.\.venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Server

Start the FastAPI development server:

```bash
python -m uvicorn src.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Interactive Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

## Run Automated Tests

Run all tests using:

```bash
python -m pytest
```

Expected output:

```
6 passed
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome endpoint |
| POST | `/expenses` | Add a new expense |
| GET | `/expenses` | View all expenses |
| GET | `/expenses/category/{category}` | Filter expenses by category |
| GET | `/expenses/total` | Calculate total expenses |
| DELETE | `/expenses/{expense_id}` | Delete an expense |

---

## Data Storage

This project stores expense data **in memory** using a Python list. Data is reset whenever the server restarts. No external database is required.

---

## Testing

The project includes automated tests using **Pytest** to verify:

- Home endpoint
- Add expense
- View expenses
- Filter by category
- Calculate total expenses
- Delete expense

All tests pass successfully.

---

## Bonus Feature

FastAPI automatically provides interactive **OpenAPI/Swagger documentation** at:

```
http://127.0.0.1:8000/docs
```

This allows users to test all API endpoints directly from the browser.
