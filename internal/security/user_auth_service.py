from fastapi import HTTPException, status, Request
from fastapi.security import HTTPAuthorizationCredentials
from jose import JWTError, jwt
from functools import lru_cache
from typing import Optional
from datetime import datetime, timedelta

from internal.config.jwt_configuration import get_jwt_configuration, JWTConfiguration

class UserAuthService():

    jwtConfiguration: JWTConfiguration

    def __init__(self):
        self.jwtConfiguration = get_jwt_configuration()
    
    #def get_current_user_id_or_raise_http_exception(self, request: Request) -> int:
    def get_current_user_id_or_raise_http_exception(self, credentials: Optional[HTTPAuthorizationCredentials]) -> int:
        user_id: int = self.get_current_user_id(credentials=credentials)
        if user_id == 0:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
        )
        return user_id

    #def get_current_user_id(self, request: Request) -> int:
    def get_current_user_id(self, credentials: Optional[HTTPAuthorizationCredentials]) -> int:
        if credentials is None:
            return 0
        
        token: str = credentials.credentials
        user_id: int = 0
        try:
            payload = jwt.decode(
                token, 
                self.jwtConfiguration.secret_key, 
                algorithms=[self.jwtConfiguration.algorithm]
            )
            user_id_str: str = payload.get("sub")
            if user_id_str is None:
                return 0
            user_id = int(user_id_str)
        except JWTError:
            return 0
        return user_id

    def create_access_token(self, user_id: int) -> str:
        to_encode: dict = {"sub": str(user_id)}
        expire = datetime.utcnow() + timedelta(minutes=self.jwtConfiguration.access_token_expire_minutes)
        to_encode.update({"exp": expire})

        encoded_jwt = jwt.encode(
            to_encode, 
            self.jwtConfiguration.secret_key, 
            algorithm=self.jwtConfiguration.algorithm
        )

        return encoded_jwt

@lru_cache
def get_user_auth_service() -> UserAuthService:
    return UserAuthService()