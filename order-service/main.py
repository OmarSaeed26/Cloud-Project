from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import uuid

app = FastAPI()

# In-memory orders storage
orders = []

class Order(BaseModel):
    order_id: str
    user_id: int
    items: list
    status: str

@app.post("/orders")
def create_order(user_id: int):
    order = {
        "order_id": str(uuid.uuid4()),
        "user_id": user_id,
        "items": [],
        "status": "CREATED"
    }
    orders.append(order)
    return order

@app.get("/orders")
def get_orders():
    return orders

@app.get("/orders/{order_id}")
def get_order(order_id: str):
    for order in orders:
        if order["order_id"] == order_id:
            return order
    return {"message": "Order not found"}
