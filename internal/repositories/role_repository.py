
from sqlalchemy.orm import Session
from typing import Optional

from internal.models.role import Role

class RoleRepository:

    db: Session

    def __init__(self, db: Session):
        self.db = db
    
    def find_by_name(self, name: str) -> Optional[Role]:
        return self.db.query(Role).filter(Role.name == name).first()
    
    def add(self, obj: Role) -> Role:
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj
    
    def update(self, obj: Role) -> None:
        self.db.query(Role).filter(Role.id == obj.id)\
            .update({
                Role.name : obj.name,
            }, synchronize_session = False)
        self.db.commit()