# Todo API (FastAPI)

A barebones CRUD todo API in FastAPI. Tasks are saved to `tasks.json`, so they persist across server restarts.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| GET | `/tasks` | List all tasks |
| POST | `/tasks` | Create a task: `{"title": "...", "done": false}` |
| PUT | `/tasks/{task_id}` | Replace a task (send the full task) |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Run it

```bash
cd fastapi
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
fastapi dev main.py
```

Then open http://127.0.0.1:8000/docs to try every endpoint.
