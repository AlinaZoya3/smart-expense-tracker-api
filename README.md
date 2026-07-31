# Smart Expense Tracker API

## Overview

The Smart Expense Tracker API is a RESTful web service built using FastAPI. It allows users to manage personal expenses by adding, viewing, filtering, calculating totals, and deleting expense records.

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Delete an expense
- Automated tests using Pytest
- Interactive API documentation using Swagger UI

## Tech Stack

- Python 3.13
- FastAPI
- Uvicorn
- Pytest
- Pydantic

## Project Structure

```
expense-tracker/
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
└── AI_NOTES.md
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project:

```bash
cd expense-tracker
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Server

```bash
uvicorn src.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

## Run Tests

```bash
pytest
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Welcome endpoint |
| POST | /expenses | Add a new expense |
| GET | /expenses | View all expenses |
| GET | /expenses/category/{category} | Filter expenses by category |
| GET | /expenses/total | Calculate total expenses |
| DELETE | /expenses/{expense_id} | Delete an expense |