from datetime import datetime, timezone

from sqlalchemy import String, DateTime, Text, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base

class Event(Base):
    __tablename__ = 'events'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String)
    description: Mapped[str | None] = mapped_column(Text,default=None)
    status: Mapped[str] = mapped_column(String, default="planned") #"planned" | "confirmed" | "cancelled")
    location: Mapped[str | None] = mapped_column(String, default=None)
    owner_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id'))

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    owner: Mapped["User"] = relationship(back_populates="events")

#relationship - pozwala pobrać powiązane dane przez atrybut (event.owner, user.events),
# zamiast pisać własne zapytanie select. SQLAlchemy sam wykonuje to zapytanie w tle.
# W async trzeba mu jednak powiedzieć, żeby dane załadował od razu (selectinload).

#back_populates - synchronizacja tylko na obiektach w Pythonie, w pamięci