# Wallet API (FastAPI + Swagger)

Simple Wallet Management API with FastAPI.
APIs: create user, add/spend money, check balance. Swagger UI: `/docs`.

## Run locally
1. Install: `pip install -r requirements.txt`
2. Run: `uvicorn main:app --reload`
3. Swagger: `http://127.0.0.1:8000/docs`

## Example requests
1. Create user (POST /create_user)
```json
{ "username": "Gnana"}
{"username": "Gnana","amount":1000}
{"username":"Gnana","amount":140}
{"username":"Gnana","amount":60}
