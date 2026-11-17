#get_db, get_current_user, require_role
from sqlalchemy.ext.asyncio import AsyncSession
from collections.abc import AsyncGenerator

from .databse import async_session


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with async_session() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
