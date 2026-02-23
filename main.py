from fastapi import FastAPI
from models import ProductVal
app = FastAPI()

@app.get('/')
def greet():
    return "Hello Suraj"

Products = [
  {
    "id": 1,
    "name": "Product A",
    "description": "This is a description for Product A",
    "price": 100,
    "quantity": 10
  },
  {
    "id": 2,
    "name": "Product B",
    "description": "This is a description for Product B",
    "price": 250,
    "quantity": 5
  },
  {
    "id": 3,
    "name": "Product C",
    "description": "This is a description for Product C",
    "price": 75,
    "quantity": 20
  },
  {
    "id": 4,
    "name": "Product D",
    "description": "This is a description for Product D",
    "price": 180,
    "quantity": 8
  },
  {
    "id": 5,
    "name": "Product E",
    "description": "This is a description for Product E",
    "price": 300,
    "quantity": 15
  }
]


@app.get('/products')
def get_products():
    return Products

@app.get('/product/{id}')
def one_product(id: int):
    for prod in Products:
        if prod.id == id:
            return prod
        
    return "product not found"


@app.post('/product')
def add(product: ProductVal):
    Products.append(product)
    return product