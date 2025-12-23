from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Data Storage (In-memory)
products = []

# Product Model
class Product(BaseModel):
    id: int
    name: str
    price: float
    quantity: int

# Routes
@app.get("/products", response_model=List[Product])
def get_products():
    return products

@app.post("/products")
def add_product(product: Product):
    products.append(product)
    return {"message": "Product added successfully"}

@app.put("/products/{product_id}")
def update_product(product_id: int, product: Product):
    for i, p in enumerate(products):
        if p.id == product_id:
            products[i] = product
            return {"message": "Product updated successfully"}
    return {"message": "Product not found"}

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    global products
    products = [p for p in products if p.id != product_id]
    return {"message": "Product deleted successfully"}
