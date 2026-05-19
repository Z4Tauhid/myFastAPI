from fastapi import FastAPI
from routers.users import userRouter as userPath
from routers.products import productRouter as productPath

app = FastAPI()

app.include_router(userPath)
app.include_router(productPath)

@app.get("/")
def root():
    return{"message": "Cloud Store API is Loading"}