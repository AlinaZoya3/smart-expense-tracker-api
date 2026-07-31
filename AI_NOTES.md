# AI Usage Notes

## AI Tool Used

- ChatGPT

## How AI Was Used

I used ChatGPT as a learning assistant throughout this assignment. It helped me understand FastAPI, REST APIs, project structure, Python concepts, and how to write automated tests using Pytest. Instead of only generating code, I used it to learn why the code works.

## What Was AI Generated

- Initial FastAPI endpoint examples.
- Guidance on organizing the project into `main.py`, `routes.py`, `models.py`, and `storage.py`.
- Sample Pytest test cases.
- README template and documentation guidance.

## What I Validated, Tested, and Changed

- Built and organized the project structure manually.
- Created the Expense model using Pydantic.
- Implemented API endpoints for adding, viewing, filtering, calculating totals, and deleting expenses.
- Tested every endpoint using Swagger UI.
- Wrote and executed automated tests using Pytest.
- Installed and configured missing dependencies such as `pytest` and `httpx`.
- Fixed import errors and project structure issues.
- Verified that all six automated tests passed successfully.
- Reviewed each AI-generated suggestion, understood its purpose, and modified it when necessary before using it.

## AI Suggestions Not Used

- Some import statements and project structure suggestions were adjusted to match the final implementation.
- I verified the final implementation through manual testing and automated tests instead of accepting all AI suggestions without review.

## Learning Outcome

Through this assignment, I learned:
- FastAPI fundamentals and REST API development.
- How Pydantic validates request data.
- How API routing works using `APIRouter`.
- How to write and run automated tests with Pytest.
- How to debug dependency, import, and project structure issues.
- The importance of verifying AI-generated code through testing and understanding rather than using it without validation.