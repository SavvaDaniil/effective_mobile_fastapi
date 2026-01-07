
from internal.db.database_base import PosgtreBase
from sqlalchemy import Column, Integer, String, ForeignKey, Boolean, text
from sqlalchemy.orm import relationship

class AccessRoleRule(PosgtreBase):
    __tablename__ = "access_roles_rules"

    id = Column("id", Integer, primary_key = True)
    
    role_id = Column("role_id", Integer, ForeignKey('roles.id'))
    role = relationship("Role", back_populates="access_roles_rules", lazy="joined")
    
    business_element_id = Column("business_element_id", Integer, ForeignKey('business_elements.id'))
    business_element = relationship("BusinessElement", back_populates="access_roles_rules", lazy="joined")
    
    read_permission = Column("read_permission", Boolean, nullable=False, server_default=text("false"))
    read_all_permission = Column("read_all_permission", Boolean, nullable=False, server_default=text("false"))
    create_permission = Column("create_permission", Boolean, nullable=False, server_default=text("false"))
    update_permission = Column("update_permission", Boolean, nullable=False, server_default=text("false"))
    update_all_permission = Column("update_all_permission", Boolean, nullable=False, server_default=text("false"))
    delete_permission = Column("delete_permission", Boolean, nullable=False, server_default=text("false"))
    delete_all_permission = Column("delete_all_permission", Boolean, nullable=False, server_default=text("false"))



