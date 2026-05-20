# Finance Tracker API

A personal finance REST API built with FastAPI and SQLite.
Track your income and expenses, filter by category, and monitor your balance.

## Tech Stack

- Python 3.x
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- Uvicorn

## Getting Started

### 1. Clone the repository

git clone https://github.com/YOUR_USERNAME/finance-tracker.git
cd finance-tracker

### 2. Create and activate virtual environment

python -m venv venv
source venv/bin/activate

### 3. Install dependencies

pip install -r requirements.txt

### 4. Run the server

uvicorn main:app --reload

The API will be live at http://127.0.0.1:8000

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /transactions/ | Create a transaction |
| GET | /transactions/ | List all transactions |
| GET | /transactions/{id} | Get a single transaction |
| DELETE | /transactions/{id} | Delete a transaction |

## Filtering

GET /transactions/?type=expense
GET /transactions/?category=food
GET /transactions/?type=income&category=salary

## Interactive Docs

FastAPI generates automatic docs at:
http://127.0.0.1:8000/docs