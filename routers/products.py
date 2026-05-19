from fastapi import APIRouter
from services.productSerice import get_all_products, create_product
from models.productModel import ProductResponse, Product

productRouter = APIRouter()

@productRouter.get("/products",response_model = list[ProductResponse])
def get_products():
    return get_all_products()

@productRouter.post("/products", response_model = ProductResponse)
def add_product(product: Product):
    return create_product(product)