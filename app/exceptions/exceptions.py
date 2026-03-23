class AppError(Exception):
    status_code = 400

    def __init__(self, message):
        self.message = message

class NotFoundError(AppError):
    status_code = 404
    default_message = "Recurso no encontrado"

    def __init__(self, message=None):
        super().__init__(message or self.default_message)

class ConflictError(AppError):
    status_code = 409
    default_message = "Confict"

    def __init__(self, message=None):
        super().__init__(message or self.default_message)

class UnauthorizedError(AppError):
    status_code = 401
    default_message = "Debe autenticarse para consultar este recurso"

    def __init__(self, message=None):
        super().__init__(message or self.default_message)

