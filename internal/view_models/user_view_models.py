from pydantic import BaseModel
from typing import Optional

from internal.models.user import User

class UserProfileViewModel(BaseModel):
    id: int
    username: Optional[str] = None
    lastname: Optional[str] = None
    firstname: Optional[str] = None
    patronymic: Optional[str] = None

    @classmethod
    def create_from_user(cls, user: User):
        return UserProfileViewModel(
            id=user.id,
            username=user.username,
            lastname=user.lastname,
            firstname=user.firstname,
            patronymic=user.patronymic
        )