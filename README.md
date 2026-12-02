# DocMind AI

A document assistant in development, built with Python and FastAPI.

## Current features

- List documents with `GET /documents`.
- Get a document by ID with `GET /documents/{document_id}`.
- Create a document record with `POST /documents`.

Document records are stored in memory and reset when the server restarts.

## Run locally

1. Create and activate a Python virtual environment.
2. Install dependencies with `python -m pip install -r requirements.txt`.
3. Start the server with `python -m uvicorn main:app --reload`.
4. Open `http://127.0.0.1:8000/docs` to try the API.