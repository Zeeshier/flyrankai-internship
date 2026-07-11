# FlyRank BE-01 — First API Endpoint

A minimal backend server exposing two JSON endpoints, built with FastAPI.

Assignment: Backend AI Engineering, Week 1 (BE-01).

## Endpoints

| Method | Path            | Response                                        |
| ------ | --------------- | ----------------------------------------------- |
| GET    | `/`             | `{"status": "ok", "service": "flyrank-be-01"}`  |
| GET    | `/hello/{name}` | `{"message": "Hello, {name}!"}`                 |

## Run locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the server
uvicorn main:app --reload
```

The server runs at `http://127.0.0.1:8000`.

## Test it

**With curl:**

```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/hello/zeeshan
```

**In the browser**, open:

- http://127.0.0.1:8000/
- http://127.0.0.1:8000/hello/zeeshan
- http://127.0.0.1:8000/docs — auto-generated interactive API docs (a FastAPI freebie)

## How it works

The request → response loop from the server side: the browser or curl sends an
HTTP GET request to a path, FastAPI matches it to a Python function, and returns
the function's dict as a JSON response.
