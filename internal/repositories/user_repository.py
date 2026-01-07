
from sqlalchemy.orm import Session
from typing import Optional

from internal.models.user import User

class UserRepository:

    db: Session

    def __init__(self, db: Session):
        self.db = db

    def find_by_id(self, id: int) -> Optional[User]:
        return self.db.query(User).filter(User.id == id).first()
    
    def find_by_username(self, username: str) -> Optional[User]:
        return self.db.query(User).filter(User.username == username).first()
    
    def find_by_username_except_user_id(self, username: str, user_id: int) -> Optional[User]:
        return self.db.query(User).filter((User.username == username) & (User.id != user_id)).first()
    
    def add(self, obj: User) -> User:
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj
    
    def update(self, obj: User) -> None:
        self.db.query(User).filter(User.id == obj.id)\
            .update({
                User.username : obj.username,
                User.password : obj.password,
                User.auth_key : obj.auth_key,
                User.lastname : obj.lastname,
                User.firstname : obj.firstname,
                User.patronymic : obj.patronymic,
                User.is_active  : obj.is_active,
            }, synchronize_session = False)
        self.db.commit()