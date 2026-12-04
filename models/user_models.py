from pydantic import BaseModel


class User(BaseModel):
    email: str
    name: str


class UserSuccess(BaseModel):
    success: bool
    user: User
    accessToken: str
    refreshToken: str


class UserError(BaseModel):
    success: bool
    message: str
