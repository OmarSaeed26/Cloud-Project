from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, List

app = FastAPI()

# user_id -> list of cart items
carts: Dict[int, List[dict]] = {}

class CartItem(BaseModel):
    product_id: int
    quantity: int

@app.post("/cart/add")
def add_to_cart(user_id: int, item: CartItem):
    if user_id not in carts:
        carts[user_id] = []
    carts[user_id].append(item.dict())
    return {"message": "Item added to cart"}

@app.get("/cart/{user_id}")
def get_cart(user_id: int):
    return carts.get(user_id, [])

@app.post("/cart/remove")
def remove_from_cart(user_id: int, product_id: int):
    if user_id in carts:
        carts[user_id] = [
            i for i in carts[user_id]
            if i["product_id"] != product_id
        ]
    return {"message": "Item removed from cart"}
