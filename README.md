# Task API

A simple CRUD API built with Python and FastAPI.

## Features

- View all tasks
- View one task
- Create a task
- Update a task
- Delete a task
- Health check endpoint
- Swagger API documentation

## Install

Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install the required packages:

```bash
pip install fastapi uvicorn
```

## Run

Start the server:

```bash
uvicorn main:app --reload
```

Open the API:

```text
http://127.0.0.1:8000
```

Open Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Show API information |
| GET | `/health` | Check server health |
| GET | `/tasks` | List all tasks |
| GET | `/tasks/{task_id}` | Get one task |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Example curl command

```bash
curl -i http://localhost:8000/tasks
```

## Example output

```text
HTTP/1.1 200 OK
server: uvicorn
content-type: application/json

[
  {"id":1,"title":"Learn Python","done":false},
  {"id":2,"title":"Build an API","done":false},
  {"id":3,"title":"Practice Git","done":true}
]
```

## Important note

The tasks are stored in memory, so they reset when the server restarts.
