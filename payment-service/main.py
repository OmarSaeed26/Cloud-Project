from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Payment(BaseModel):
    order_id: str
    amount: float

@app.post("/pay")
def make_payment(payment: Payment):

    return {"order_id": payment.order_id, "status": "PAID"}
