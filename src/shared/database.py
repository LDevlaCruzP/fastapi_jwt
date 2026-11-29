"""Gestión del engine y del factor de sesiones.

No importa modelos concretos: recibe el ``MetaData`` que se le pasa desde la
composición (app factory). Así esta capa sigue siendo independiente de la
infraestructura de persistencia concreta.
"""

from sqlalchemy import MetaData
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)


class Database:
    def __init__(self, url: str, metadata: MetaData | None = None) -> None:
        self.engine: AsyncEngine = create_async_engine(url, pool_pre_ping=True)
        self.session_factory: async_sessionmaker[AsyncSession] = async_sessionmaker(
            self.engine, expire_on_commit=False, autoflush=False
        )
        self.metadata = metadata

    async def create_all(self) -> None:
        """Solo para tests con SQLite. Producción usa Alembic."""
        if self.metadata is None:
            raise RuntimeError("No se registró metadata para create_all()")
        async with self.engine.begin() as connection:
            await connection.run_sync(self.metadata.create_all)

    async def dispose(self) -> None:
        await self.engine.dispose()
