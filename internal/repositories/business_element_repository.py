
from sqlalchemy.orm import Session
from typing import Optional

from internal.models.business_element import BusinessElement

class BusinessElementRepository:

    db: Session

    def __init__(self, db: Session):
        self.db = db
    
    def find_by_id(self, id: int) -> Optional[BusinessElement]:
        return self.db.query(BusinessElement).filter(BusinessElement.id == id).first()
    
    def find_by_name(self, name: str) -> Optional[BusinessElement]:
        return self.db.query(BusinessElement).filter(BusinessElement.name == name).order_by(BusinessElement.id).first()
    
    def add(self, obj: BusinessElement) -> BusinessElement:
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj
    
    def update(self, obj: BusinessElement) -> None:
        self.db.query(BusinessElement).filter(BusinessElement.id == obj.id)\
            .update({
                BusinessElement.name : obj.name,
            }, synchronize_session = False)
        self.db.commit()