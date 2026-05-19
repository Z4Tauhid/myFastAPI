from pydantic import BaseModel

class UsersModel(BaseModel):
     id: int
     name: str
     power: float
     availibility: bool
     secret: str

class UsersModelResponse(BaseModel):
     id: int
     name: str
     power: float
     availibility: bool
     
