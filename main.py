from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import re

app = FastAPI()

class ExtractRequest(BaseModel):
    text: str

class ExtractResponse(BaseModel):
    vendor: str
    amount: float
    currency: str
    date: str


@app.post("/extract", response_model=ExtractResponse)
def extract(req: ExtractRequest):
    if not req.text or not req.text.strip():
        raise HTTPException(status_code=422, detail="Empty input")

    text = req.text

    # Vendor: assume line containing "Ltd" or "Inc" or capitalized phrase
    vendor_match = re.search(r"([A-Z][A-Za-z0-9&\-\s,\.]+(Ltd|Inc|LLC|Corporation|Corp)?)", text)
    vendor = vendor_match.group(1).strip() if vendor_match else "Unknown"

    # Amount: capture number with optional decimals
    amount_match = re.search(r"(\d+(?:\.\d{1,2})?)", text)
    amount = float(amount_match.group(1)) if amount_match else 0.0

    # Currency: USD / EUR / GBP
    currency_match = re.search(r"\b(USD|EUR|GBP)\b", text.upper())
    currency = currency_match.group(1) if currency_match else "USD"

    # Date: YYYY-MM-DD
    date_match = re.search(r"\b(\d{4}-\d{2}-\d{2})\b", text)
    date = date_match.group(1) if date_match else "1970-01-01"

    return ExtractResponse(
        vendor=vendor,
        amount=amount,
        currency=currency,
        date=date
    )
