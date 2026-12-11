import json
import os

FILE_PATH = "data/transactions.json"

def load_transactions() -> list:
    if not os.path.exists(FILE_PATH):
        return []
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        return []

def save_transactions(transactions: list) -> None:
    os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(transactions, file, indent=4)
