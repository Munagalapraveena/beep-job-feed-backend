# Beep Job Feed — Backend track
Python API for 325 fictional job posts. Python 3.10+ required.

## Run locally
```sh
python -m pip install -r requirements.txt
python -m pytest -q
python -m uvicorn app:app --reload
```
Open http://127.0.0.1:8000/docs for interactive API documentation.

## API
- GET /jobs — fresher jobs, newest first
- GET /jobs?city=Pune&q=analyst — filter city and title
- GET /jobs?fresher_only=false — include experienced roles

Search uses case-insensitive title substring matching, normalized cities, and company/title/city deduplication. The newest eligible duplicate is retained.

## Deploy (Render)
Create a Python web service from the public GitHub repository.
Build command: `pip install -r requirements.txt`
Start command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
Deployment is optional and has not yet been verified.
