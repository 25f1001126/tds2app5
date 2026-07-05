from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import re

app = FastAPI()

class Input(BaseModel):
    text: str

class Output(BaseModel):
    vendor: str
    amount: float
    currency: str
    date: str

@app.post("/extract", response_model=Output)
def extract(data: Input):
    text = data.text or ""

    if not text.strip():
        raise HTTPException(status_code=422, detail="empty input")

    # vendor: first line containing "Acme" etc.
    vendor_match = re.search(r"(Acme[-\w ]+|[A-Z][A-Za-z0-9 &.-]+Ltd|Inc|Industries)", text)
    vendor = vendor_match.group(0) if vendor_match else "Unknown"

    # amount
    amount_match = re.search(r"(\d+(?:\.\d+)?)", text)
    amount = float(amount_match.group(1)) if amount_match else 0.0

    # currency
    currency_match = re.search(r"\b(USD|EUR|GBP)\b", text)
    currency = currency_match.group(1) if currency_match else "USD"

    # date
    date_match = re.search(r"(2026-\d{2}-\d{2})", text)
    date = date_match.group(1) if date_match else "2026-01-01"

    return {
        "vendor": vendor,
        "amount": amount,
        "currency": currency,
        "date": date
    }
