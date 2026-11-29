"""Declarative base de SQLAlchemy.

Solo la infraestructura conoce SQLAlchemy. El dominio usa dataclasses puras.
"""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass
