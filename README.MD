# AI Book Analysis Platform

A FastAPI-based REST API that allows users to analyze books using AI, store analysis results, and manage their personal book collection.

## Features

### Authentication

* User Registration
* User Login
* JWT Token Authentication
* Role-Based Access Control (Regular User / Admin)

### AI Book Analysis

* Generate book summary
* Predict book sentiment
* Estimate difficulty level
* Identify target audience
* Extract key themes
* Predict book rating

### User Features

* Analyze and save books
* View personal book collection
* View individual book details
* Dashboard with statistics

### Admin Features

* View all books submitted by users

---

## Tech Stack

* Python
* FastAPI
* Pydantic
* SQLite
* JWT Authentication
* Groq AI API

---

## Project Structure

```text
Book_analayzer_project/
│
├── main.py
├── auth.py
├── database.py
├── ai_service.py
├── README.md
├── requirements.txt
└── books.db
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Book_analayzer_project.git
```

Move into the project directory:

```bash
cd Book_analayzer_project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
uvicorn main:app --reload
```

API will be available at:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Authentication

| Method | Endpoint  |
| ------ | --------- |
| POST   | /register |
| POST   | /login    |

### Books

| Method | Endpoint         |
| ------ | ---------------- |
| POST   | /books/analyze   |
| GET    | /books           |
| GET    | /books/{book_id} |

### Dashboard

| Method | Endpoint   |
| ------ | ---------- |
| GET    | /dashboard |

### Admin

| Method | Endpoint     |
| ------ | ------------ |
| GET    | /admin/books |

---

## Example Workflow

1. Register a user
2. Login and get JWT token
3. Submit a book for analysis
4. Save AI-generated analysis
5. View saved books
6. Check dashboard statistics

---

## Author

Jatin
