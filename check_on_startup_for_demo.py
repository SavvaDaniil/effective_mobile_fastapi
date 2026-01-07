from typing import Optional

from internal.models.role import Role
from internal.models.user import User
from internal.models.access_role_rule import AccessRoleRule
from internal.models.business_element import BusinessElement


from internal.db.database_session import get_engine, get_startup_db
from internal.db.database_base import PosgtreBase

from internal.repositories.role_repository import RoleRepository
from internal.repositories.user_repository import UserRepository
from internal.repositories.business_element_repository import BusinessElementRepository
from internal.repositories.access_role_rule_repository import AccessRoleRuleRepository
from internal.services.user_service import UserService
from internal.dto.user_dto import UserRegistrationDTO

def check_on_startup():
    engine = get_engine()
    PosgtreBase.metadata.create_all(bind=engine)

    with get_startup_db() as db:

        roleRepository: RoleRepository = RoleRepository(db=db)
        roleNames: list[str] = ["admin", "manager", "user", "guest"]
        for roleName in roleNames:
            if roleRepository.find_by_name(roleName) is None:
                role = Role()
                role.name = roleName
                roleRepository.add(obj=role)
        
        businessElementRepository: BusinessElementRepository = BusinessElementRepository(db=db)
        businessElementNames: list[str] = ["users", "goods", "shops", "orders"]
        for businessElementName in businessElementNames:
            if businessElementRepository.find_by_name(businessElementName) is None:
                businessElement = BusinessElement()
                businessElement.name = businessElementName
                businessElementRepository.add(obj=businessElement)


        accessRoleRuleRepository: AccessRoleRuleRepository = AccessRoleRuleRepository(db=db)

        # admin
        role_admin: Optional[Role] = roleRepository.find_by_name(name="admin")
        if role_admin is None:
            raise Exception("role \"admin\" not added")
        
        businessElement_users: Optional[BusinessElement] = businessElementRepository.find_by_name(name="users")
        if businessElement_users is None:
            raise Exception("businessElement \"users\" not added")
        
        businessElement_goods: Optional[BusinessElement] = businessElementRepository.find_by_name(name="goods")
        if businessElement_goods is None:
            raise Exception("businessElement \"goods\" not added")
        
        businessElement_shops: Optional[BusinessElement] = businessElementRepository.find_by_name(name="shops")
        if businessElement_shops is None:
            raise Exception("businessElement \"shops\" not added")
        
        businessElement_orders: Optional[BusinessElement] = businessElementRepository.find_by_name(name="orders")
        if businessElement_orders is None:
            raise Exception("businessElement \"orders\" not added")

        businessElements_for_admin: list[BusinessElement] = [businessElement_users, businessElement_goods, businessElement_shops, businessElement_orders]
        for businessElement_for_admin in businessElements_for_admin:
            if accessRoleRuleRepository.find_by_role_id_with_business_element_id(role_id=role_admin.id, businessElement_id=businessElement_for_admin.id) is None:
                accessRoleRule = AccessRoleRule()
                accessRoleRule.role_id = role_admin.id
                accessRoleRule.business_element_id = businessElement_for_admin.id
                accessRoleRule.read_permission = True
                accessRoleRule.read_all_permission = True
                accessRoleRule.update_permission = True
                accessRoleRule.update_all_permission = True
                accessRoleRule.delete_permission = True
                accessRoleRule.delete_all_permission = True
                accessRoleRuleRepository.add(obj=accessRoleRule)
        
        # manager
        role_manager: Optional[Role] = roleRepository.find_by_name(name="manager")
        if role_manager is None:
            raise Exception("role \"manager\" not added")
        
        businessElements_for_manager: list[BusinessElement] = [businessElement_users, businessElement_goods, businessElement_orders]
        for businessElement_for_manager in businessElements_for_manager:
            if accessRoleRuleRepository.find_by_role_id_with_business_element_id(role_id=role_manager.id, businessElement_id=businessElement_for_manager.id) is None:
                accessRoleRule = AccessRoleRule()
                accessRoleRule.role_id = role_manager.id
                accessRoleRule.business_element_id = businessElement_for_manager.id
                accessRoleRule.read_permission = True
                accessRoleRule.read_all_permission = True
                accessRoleRule.update_permission = True
                accessRoleRule.update_all_permission = True
                accessRoleRule.delete_permission = True
                accessRoleRule.delete_all_permission = True
                accessRoleRuleRepository.add(obj=accessRoleRule)
        
        # user
        role_user: Optional[Role] = roleRepository.find_by_name(name="user")
        if role_user is None:
            raise Exception("role \"user\" not added")
        
        businessElements_for_user: list[BusinessElement] = [businessElement_users, businessElement_goods, businessElement_orders]
        for businessElement_for_user in businessElements_for_user:
            if accessRoleRuleRepository.find_by_role_id_with_business_element_id(role_id=role_user.id, businessElement_id=businessElement_for_user.id) is None:
                accessRoleRule = AccessRoleRule()
                accessRoleRule.role_id = role_user.id
                accessRoleRule.business_element_id = businessElement_for_user.id
                accessRoleRule.read_permission = True
                accessRoleRule.read_all_permission = True
                accessRoleRuleRepository.add(obj=accessRoleRule)


        userRepository: UserRepository = UserRepository(db=db)
        userService: UserService = UserService(db=db)
        if userRepository.find_by_username(username="user_admin") is None:
            userService.registration(
                userRegistrationDTO=UserRegistrationDTO(
                    username="user_admin",
                    password="123",
                    password_again="123",
                    firstname="123",
                    lastname="123",
                    patronymic="123"
                )
            )
        
        user: Optional[User] = userRepository.find_by_username(username="user_admin")
        if user is None:
            raise Exception("user \"user_admin\" not added")

        user.role = role_admin
        userRepository.update(obj=user)
        

        if userRepository.find_by_username(username="user_manager") is None:
            userService.registration(
                userRegistrationDTO=UserRegistrationDTO(
                    username="user_manager",
                    password="123",
                    password_again="123",
                    firstname="123",
                    lastname="123",
                    patronymic="123"
                )
            )
        user = userRepository.find_by_username(username="user_manager")
        if user is None:
            raise Exception("user \"user_manager\" not added")

        user.role = role_manager
        userRepository.update(obj=user)
        

        if userRepository.find_by_username(username="user_user") is None:
            userService.registration(
                userRegistrationDTO=UserRegistrationDTO(
                    username="user_user",
                    password="123",
                    password_again="123",
                    firstname="123",
                    lastname="123",
                    patronymic="123"
                )
            )
        user = userRepository.find_by_username(username="user_user")
        if user is None:
            raise Exception("user \"user_user\" not added")

        user.role = role_user
        userRepository.update(obj=user)
        

        role_guest: Optional[Role] = roleRepository.find_by_name(name="guest")
        if role_guest is None:
            raise Exception("role \"guest\" not added")
        
        if userRepository.find_by_username(username="user_guest") is None:
            userService.registration(
                userRegistrationDTO=UserRegistrationDTO(
                    username="user_guest",
                    password="123",
                    password_again="123",
                    firstname="123",
                    lastname="123",
                    patronymic="123"
                )
            )
        user = userRepository.find_by_username(username="user_guest")
        if user is None:
            raise Exception("user \"user_guest\" not added")

        user.role = role_guest
        userRepository.update(obj=user)
