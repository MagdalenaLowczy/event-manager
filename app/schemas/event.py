# Pydantic: EventCreate, EventUpdate, EventResponse
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

EventStatus = Literal["planned", "confirmed", "cancelled"]


class EventCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str | None = None
    location: str | None = Field(None, max_length=200)
    status: EventStatus
    owner_id: int  # do zmiany przy dodaniu tokenów


class EventUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=100)
    description: str | None = None
    location: str | None = Field(None, max_length=200)
    status: EventStatus | None = None


class EventResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    location: str | None
    status: EventStatus
    owner_id: int
    created_at: datetime
    updated_at: datetime
