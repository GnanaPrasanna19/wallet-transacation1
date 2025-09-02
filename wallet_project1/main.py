from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Wallet API", description="A simple wallet management system", version="1.0")

# --- Models ---
class User(BaseModel):
    username: str
    balance: float = 0.0

class Transaction(BaseModel):
    username: str
    amount: float

# --- Storage (temporary, in-memory) ---
wallets = {}

# --- Endpoints ---
@app.post("/create_user")
def create_user(user: User):
    if user.username in wallets:
        return {"message": "User already exists"}
    wallets[user.username] = user.balance
    return {"message": f"User {user.username} created", "balance": user.balance}

@app.get("/wallet/balance/{username}")
def get_balance(username: str):
    if username not in wallets:
        return {"error": "User not found"}
    return {"username": username, "balance": wallets[username]}

@app.post("/wallet/add")
def add_money(txn: Transaction):
    if txn.username not in wallets:
        return {"error": "User not found"}
    wallets[txn.username] += txn.amount
    return {"message": "Amount added", "new_balance": wallets[txn.username]}

@app.post("/wallet/spend")
def spend_money(txn: Transaction):
    if txn.username not in wallets:
        return {"error": "User not found"}
    if wallets[txn.username] < txn.amount:
        return {"error": "Insufficient balance"}
    wallets[txn.username] -= txn.amount
    return {"message": "Amount spent", "new_balance": wallets[txn.username]}
