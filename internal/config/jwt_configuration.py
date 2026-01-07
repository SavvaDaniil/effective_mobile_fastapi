
from pydantic_settings import BaseSettings
from functools import lru_cache

class JWTConfiguration(BaseSettings):

    secret_key: str
    algorithm: str
    access_token_expire_minutes: int

    model_config = {
        "extra": "ignore",
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "env_prefix": "JWT_"
    }

    # class Config:
    #     env_file = ".env"
    #     env_file_encoding = "utf-8"
    #     env_prefix = "JWT_"
    

@lru_cache
def get_jwt_configuration() -> JWTConfiguration:
    return JWTConfiguration()
