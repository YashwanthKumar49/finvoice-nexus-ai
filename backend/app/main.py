
from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(
    title="FinVoice Nexus AI",
    description="Multilingual Agentic Banking Operations Platform",
    version="0.1.0"
)

# Pydantic model for dispute requests
class DisputeRequest(BaseModel):
    transaction_id: str
    customer_id: str
    reason: str
    description: str




# Transaction data model
class Transaction(BaseModel):
    transaction_id: str
    customer_id: str
    merchant: str
    amount: float
    currency: str
    status: str


# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to FinVoice Nexus AI",
        "status": "Application is running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "FinVoice Nexus AI"
    }


# Sample banking transactions
transactions = [
    {
        "transaction_id": "TXN1001",
        "customer_id": "CUST001",
        "merchant": "Amazon",
        "amount": 2500,
        "currency": "INR",
        "status": "SUCCESS"
    },
    {
        "transaction_id": "TXN1002",
        "customer_id": "CUST001",
        "merchant": "Swiggy",
        "amount": 450,
        "currency": "INR",
        "status": "SUCCESS"
    },
    {
        "transaction_id": "TXN1003",
        "customer_id": "CUST001",
        "merchant": "Flipkart",
        "amount": 1200,
        "currency": "INR",
        "status": "FAILED"
    }
]


# GET transactions API

# GET transactions with filters
@app.get("/api/v1/transactions")
def get_transactions(
    customer_id: str = Query(..., description="Customer ID"),
    status: str | None = Query(
        default=None,
        description="Optional transaction status"
    )
):

    # Filter transactions by customer ID
    customer_transactions = [
        transaction
        for transaction in transactions
        if transaction["customer_id"] == customer_id
    ]

    # Apply status filter if provided
    if status:
        customer_transactions = [
            transaction
            for transaction in customer_transactions
            if transaction["status"].upper() == status.upper()
        ]

    return {
        "customer_id": customer_id,
        "total_transactions": len(customer_transactions),
        "transactions": customer_transactions
    }

# Temporary in-memory dispute storage
disputes = []


# POST API to create a transaction dispute
@app.post("/api/v1/disputes", status_code=201)
def create_dispute(dispute: DisputeRequest):

    new_dispute = {
        "dispute_id": f"DISP{len(disputes) + 1001}",
        "transaction_id": dispute.transaction_id,
        "customer_id": dispute.customer_id,
        "reason": dispute.reason,
        "description": dispute.description,
        "status": "OPEN"
    }

    disputes.append(new_dispute)

    return {
        "message": "Dispute created successfully",
        "dispute": new_dispute
    }