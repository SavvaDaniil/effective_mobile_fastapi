from typing import Optional
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from fastapi import Depends

from internal.db.database_session import get_db
from internal.repositories.user_repository import UserRepository
from internal.dto.user_dto import UserLoginDTO, UserRegistrationDTO, UserProfileEditDTO
from internal.security.user_auth_service import UserAuthService
from internal.models.user import User
from internal.custom_exceptions.user_custom_exceptions import UserLoginFailedException, UsernameAlreadyExistsException, UserRegistrationFailedException, UserNotFoundException
from internal.view_models.user_view_models import UserProfileViewModel

class UserService:

    userRepository: UserRepository
    userAuthService: UserAuthService

    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

    def __init__(self, db: Session):
        self.userRepository = UserRepository(db=db)
        self.userAuthService = UserAuthService()

    def delete_self_by_user(self, user_id: int) -> None:
        user: Optional[User] = self.userRepository.find_by_id(id=user_id)
        if user is None or not user.is_active:
            raise UserNotFoundException()
        
        user.is_active = False
        self.userRepository.update(obj=user)
        

    def edit_profile(self, user_id: int, userProfileEditDTO: UserProfileEditDTO) -> None:
        user: Optional[User] = self.userRepository.find_by_id(id=user_id)
        if user is None or not user.is_active:
            raise UserNotFoundException()
        
        is_edited: bool = False
        username: str = userProfileEditDTO.username.strip()
        password: str = userProfileEditDTO.password.strip()
        password_new: str = userProfileEditDTO.password_new.strip()
        password_new_again: str = userProfileEditDTO.password_new_again.strip()
        firstname: str = userProfileEditDTO.firstname.strip()
        lastname: str = userProfileEditDTO.lastname.strip()
        patronymic: str = userProfileEditDTO.patronymic.strip()
        
        if username != user.username:
            if self.userRepository.find_by_username_except_user_id(username=username, user_id=user.id) is not None:
                raise UsernameAlreadyExistsException()

            user.username = username
            is_edited = True
        
        if lastname != user.lastname:
            user.lastname = lastname
            is_edited = True
        
        if firstname != user.firstname:
            user.firstname = firstname
            is_edited = True
        
        if patronymic != user.patronymic:
            user.patronymic = patronymic
            is_edited = True
        
        if password_new:
            if password_new != password_new_again:
                raise UserLoginFailedException()

            if not self.pwd_context.verify(password, user.password):
                raise UserLoginFailedException()
            
            user.password = self.pwd_context.hash(password_new)
            is_edited = True
        
        if is_edited:
            self.userRepository.update(obj=user)
        


    def get_profile(self, user_id: int) -> UserProfileViewModel:
        user: Optional[User] = self.userRepository.find_by_id(id=user_id)
        if user is None or not user.is_active:
            raise UserNotFoundException()
        
        return UserProfileViewModel.create_from_user(user=user)
    
    def registration(self, userRegistrationDTO: UserRegistrationDTO) -> str:
        
        username: str = userRegistrationDTO.username.strip()
        firstname: str = userRegistrationDTO.firstname.strip()
        lastname: str = userRegistrationDTO.lastname.strip()
        patronymic: str = userRegistrationDTO.patronymic.strip()
        password: str = userRegistrationDTO.password.strip()
        password_again: str = userRegistrationDTO.password_again.strip()

        if not username:
            raise UserRegistrationFailedException("username is empty")
        
        if not firstname:
            raise UserRegistrationFailedException("firstname is empty")
        
        if not lastname:
            raise UserRegistrationFailedException("lastname is empty")
        
        if not patronymic:
            raise UserRegistrationFailedException("patronymic is empty")
        
        if not password:
            raise UserRegistrationFailedException("password is empty")
        
        if not password_again:
            raise UserRegistrationFailedException("password_again is empty")

        if password != password_again:
            raise UserRegistrationFailedException("passwords not matched")
        
        if self.userRepository.find_by_username(username=username) is not None:
            raise UsernameAlreadyExistsException()
        
        user: User = User()
        user.username = username
        user.lastname = lastname
        user.firstname = firstname
        user.patronymic = patronymic
        user.password = self.pwd_context.hash(password)
        user.is_active = True
        self.userRepository.add(obj=user)

        return self.userAuthService.create_access_token(user_id=user.id)
    

    def login(self, userLoginDTO: UserLoginDTO) -> str:

        username: str = userLoginDTO.username.strip()
        password: str = userLoginDTO.password.strip()
        if not username or not password:
            raise UserLoginFailedException()
        
        user: Optional[User] = self.userRepository.find_by_username(username=username)
        if user is None:
            raise UserLoginFailedException()

        if not self.pwd_context.verify(password, user.password):
            raise UserLoginFailedException()
        
        if not user.is_active:
            raise UserLoginFailedException()

        return self.userAuthService.create_access_token(user.id)



def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(db=db)