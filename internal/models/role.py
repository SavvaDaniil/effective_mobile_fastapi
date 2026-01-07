from internal.db.database_base import PosgtreBase
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship


class Role(PosgtreBase):
    __tablename__ = "roles"

    id = Column("id", Integer, primary_key = True)
    name = Column("name", String(255))

    users = relationship("User", back_populates="role")
    access_roles_rules = relationship("AccessRoleRule", back_populates="role")