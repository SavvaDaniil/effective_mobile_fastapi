from pydantic import BaseModel

class UserLoginDTO(BaseModel):
    username: str
    password: str

class UserRegistrationDTO(UserLoginDTO):
    password_again: str
    firstname: str
    lastname: str
    patronymic: str

class UserProfileEditDTO(UserLoginDTO):
    password_new: str
    password_new_again: str
    firstname: str
    lastname: str
    patronymic: str