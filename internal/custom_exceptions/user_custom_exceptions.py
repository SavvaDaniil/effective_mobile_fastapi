
from internal.custom_exceptions.not_critical_custom_exception import NotCriticalCustomException

class UserLoginFailedException(NotCriticalCustomException):
    def __init__(self):
        super().__init__("wrong")

class UsernameAlreadyExistsException(NotCriticalCustomException):
    def __init__(self):
        super().__init__("username already exists")

class UserRegistrationFailedException(NotCriticalCustomException):
    def __init__(self, message: str):
        super().__init__(message)

class UserNotFoundException(NotCriticalCustomException):
    def __init__(self):
        super().__init__("user not found")

class UserHaveNoAccessToBusinessElementPermissionException(NotCriticalCustomException):
    def __init__(self):
        super().__init__("Forbidden")