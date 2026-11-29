"""Errores del dominio.

La capa de dominio lanza estos errores sin saber que existe HTTP. La capa de
presentación los traduce a respuestas JSON (ver ``src.main``).
"""


class DomainError(Exception):
    status_code = 500
    code = "internal_error"
    default_message = "Error inesperado"

    def __init__(self, message: str | None = None) -> None:
        self.message = message or self.default_message
        super().__init__(self.message)


# Las fases siguientes agregan aquí sus errores concretos
# (EmailAlreadyExistsError, InvalidTokenError, TaskNotFoundError, ...).
