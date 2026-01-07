


class NotCriticalCustomException(Exception):
    """Ошибки, текст которых допустимо демонстрировать пользователям"""
    
    def __init__(self, msg: str):
        self.message = msg
        super().__init__(self.message)