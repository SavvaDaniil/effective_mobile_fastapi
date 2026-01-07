
from internal.db.database_base import PosgtreBase
from sqlalchemy import Column, Integer, String, ForeignKey, Boolean, text
from sqlalchemy.orm import relationship

class User(PosgtreBase):
    __tablename__ = "users"

    id = Column("id", Integer, primary_key = True)

    username = Column("username", String(255))
    password = Column("password", String(255))
    auth_key = Column("auth_key", String(255))
    
    role_id = Column("role_id", Integer, ForeignKey('roles.id'))
    role = relationship("Role", back_populates="users", lazy="joined")

    is_active = Column("is_active", Boolean, nullable=False, server_default=text("false"))

    firstname = Column("firstname", String(255))
    lastname = Column("lastname", String(255))
    patronymic = Column("patronymic", String(255))
    