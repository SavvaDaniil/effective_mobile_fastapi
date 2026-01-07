from sqlalchemy.orm import Session
from typing import Optional, Any
from fastapi import Depends

from internal.db.database_session import get_db
from internal.repositories.business_element_repository import BusinessElementRepository
from internal.repositories.access_role_rule_repository import AccessRoleRuleRepository
from internal.repositories.user_repository import UserRepository
from internal.models.business_element import BusinessElement
from internal.models.access_role_rule import AccessRoleRule
from internal.models.user import User
from internal.custom_exceptions.business_element_custom_exception import BusinessElementNotFoundException
from internal.custom_exceptions.user_custom_exceptions import UserNotFoundException, UserHaveNoAccessToBusinessElementPermissionException

class BusinessElementService:

    businessElementRepository: BusinessElementRepository
    accessRoleRuleRepository: AccessRoleRuleRepository
    userRepository: UserRepository

    def __init__(self, db: Session):
        self.businessElementRepository = BusinessElementRepository(db=db)
        self.accessRoleRuleRepository = AccessRoleRuleRepository(db=db)
        self.userRepository = UserRepository(db=db)

    def get_by_name(self, user_id: int, businessElement_name: str) -> None:
        """Заготовка получения данных по какому-либо бизнес-элементу"""

        accessRoleRule: AccessRoleRule = self._get_access_role_rule_by_user_id_with_business_element_name(user_id=user_id, businessElement_name=businessElement_name)
        
        if not accessRoleRule.read_permission:
            raise UserHaveNoAccessToBusinessElementPermissionException()
        

    def update_by_name_and_any_value(self, user_id: int, businessElement_name: str, any_value: Any) -> None:
        """Заготовка обновления данных по какому-либо бизнес-элементу"""

        accessRoleRule: AccessRoleRule = self._get_access_role_rule_by_user_id_with_business_element_name(user_id=user_id, businessElement_name=businessElement_name)
        
        if not accessRoleRule.update_permission:
            raise UserHaveNoAccessToBusinessElementPermissionException()
        

    def delete_by_name_and_any_value(self, user_id: int, businessElement_name: str, any_value: Any) -> None:
        """Заготовка удаления данных по какому-либо бизнес-элементу"""

        accessRoleRule: AccessRoleRule = self._get_access_role_rule_by_user_id_with_business_element_name(user_id=user_id, businessElement_name=businessElement_name)
        
        if not accessRoleRule.delete_permission:
            raise UserHaveNoAccessToBusinessElementPermissionException()
    

    def _get_access_role_rule_by_user_id_with_business_element_name(self, user_id: int, businessElement_name: str) -> AccessRoleRule:

        user: Optional[User] = self.userRepository.find_by_id(id=user_id)
        if user is None or not user.is_active:
            raise UserNotFoundException()
        
        if user.role is None:
            raise UserHaveNoAccessToBusinessElementPermissionException()

        businessElement: Optional[BusinessElement] = self.businessElementRepository.find_by_name(name=businessElement_name)
        if businessElement is None:
            raise BusinessElementNotFoundException()
        
        accessRoleRule: Optional[AccessRoleRule] = self.accessRoleRuleRepository.find_by_role_id_with_business_element_id(
            role_id=user.role.id,
            businessElement_id=businessElement.id
        )
        if accessRoleRule is None:
            raise UserHaveNoAccessToBusinessElementPermissionException()
        
        return accessRoleRule

        

def get_business_element_service(db: Session = Depends(get_db)) -> BusinessElementService:
    return BusinessElementService(db=db)