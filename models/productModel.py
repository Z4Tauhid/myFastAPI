from pydantic import BaseModel

class Product (BaseModel):
    id: int
    name: str
    price: float
    availibility: bool
    secret_note: str

class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    availibility: bool
    
