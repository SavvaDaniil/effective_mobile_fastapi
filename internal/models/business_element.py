
from internal.db.database_base import PosgtreBase
from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship

class BusinessElement(PosgtreBase):
    __tablename__ = "business_elements"

    id = Column("id", Integer, primary_key = True)
    name = Column("name", String(255))

    access_roles_rules = relationship("AccessRoleRule", back_populates="business_element")