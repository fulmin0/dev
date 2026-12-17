# Task Manager API

A lightweight RESTful API built with **FastAPI** and **Pydantic** that performs basic CRUD operations and persists tasks locally in `tasks.json`.

**Dependencies:** Python 3.8+, `fastapi[standard]` (via `requirements.txt`)

## Getting Started

1. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

2. **Run the server:**

   ```bash
   fastapi dev main.py
   ```

   Open `http://127.0.0.1:8000/docs` for the interactive Swagger UI.

## Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Health check / welcome message |
| `GET` | `/tasks` | List all tasks |
| `POST` | `/tasks` | Create a new task |
| `PUT` | `/tasks/{task_id}` | Update an existing task |
| `DELETE` | `/tasks/{task_id}` | Delete a task |

## Contribute

Open an issue or submit a pull request with any bug fixes or improvements.

## License

This project is licensed under the [MIT License](LICENSE).