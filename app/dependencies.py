# zależności do Depends: get_db, get_current_user (bierze token, dekoduje go funkcją z security.py,
# ładuje użytkownika z bazy, w razie błędu 401), require_role.
from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from .database import async_session


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with async_session() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
