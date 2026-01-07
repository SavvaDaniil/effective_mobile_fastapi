from internal.custom_exceptions.not_critical_custom_exception import NotCriticalCustomException

class BusinessElementNotFoundException(NotCriticalCustomException):
    def __init__(self):
        super().__init__("business element not found")