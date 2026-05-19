from fastapi import APIRouter
from models.userModel import UsersModel, UsersModelResponse
from services.userService import get_all_users

userRouter = APIRouter()

@userRouter.get("/user", response_model = list[UsersModelResponse])
def get_user():
    return get_all_users()

@userRouter.post("/user", response_model = UsersModelResponse)
def get_userLIst(userTemplate: UsersModel):
    return userTemplate
