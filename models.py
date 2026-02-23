from pydantic import BaseModel

class ProductVal(BaseModel):
    id: int
    name: str
    description: str
    price: int
    quantity: int