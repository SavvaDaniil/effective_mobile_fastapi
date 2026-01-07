from sqlalchemy.orm import Session
from typing import Optional

from internal.models.access_role_rule import AccessRoleRule

class AccessRoleRuleRepository:

    db: Session

    def __init__(self, db: Session):
        self.db = db

    def find_by_role_id_with_business_element_id(self, role_id: int, businessElement_id: int) -> Optional[AccessRoleRule]:
        return self.db.query(AccessRoleRule).filter((AccessRoleRule.role_id == role_id) & (AccessRoleRule.business_element_id == businessElement_id)).order_by(AccessRoleRule.id.desc()).first()
    
    def add(self, obj: AccessRoleRule) -> AccessRoleRule:
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj
    
    def update(self, obj: AccessRoleRule) -> None:
        self.db.query(AccessRoleRule).filter(AccessRoleRule.id == obj.id)\
            .update({
                AccessRoleRule.role_id : obj.role_id,
                AccessRoleRule.business_element_id : obj.business_element_id,
                AccessRoleRule.read_permission : obj.read_permission,
                AccessRoleRule.read_all_permission : obj.read_all_permission,
                AccessRoleRule.update_permission : obj.update_permission,
                AccessRoleRule.update_all_permission : obj.update_all_permission,
                AccessRoleRule.delete_permission : obj.delete_permission,
                AccessRoleRule.delete_all_permission : obj.delete_all_permission,
            }, synchronize_session = False)
        self.db.commit()