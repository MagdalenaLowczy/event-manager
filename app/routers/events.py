# CRUD /event
"""2. Wydarzenia (events):
- POST /events – tworzenie wydarzenia (wymaga auth)
- GET /events – lista wydarzeń zalogowanego użytkownika (z paginacją: skip, limit)
- GET /events/{event_id} – szczegóły wydarzenia (tylko właściciel lub admin)
- PUT /events/{event_id} – aktualizacja (tylko właściciel)
- DELETE /events/{event_id} – usunięcie (właściciel lub admin)
- PATCH /events/{event_id}/confirm – oznaczenie jako potwierdzone

3. Filtrowanie i sortowanie:
- GET /events?status=planned – filtruj po statusie (planned, confirmed, cancelled)
- GET /events?priority=high – filtruj po priorytecie (low, medium, high)
- GET /events?sort_by=event_date&order=asc – sortowanie (sort_by: created_at lub event_date; order: asc lub desc)
"""

# narazie owner_id w danych wysyłanych do endpointu w schemas
# potem dodam toekny i owner_id zniknie z danych wejściowych

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..dependencies import get_db
from ..models.event import Event
from ..models.user import User
from ..schemas.event import EventCreate, EventResponse, EventUpdate

router = APIRouter(prefix="/events", tags=["events"])


async def get_event_or_404(event_id: int, db: AsyncSession):
    event = await db.get(Event, event_id)
    if not event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Event not found"
        )
    return event


@router.post(
    "/events", response_model=EventResponse, status_code=status.HTTP_201_CREATED
)
async def create_event(
    data: EventCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):

    event = Event(**data.model_dump(), owner_id=current_user)

    db.add(event)
    await db.flush()
    await db.refresh(event)
    return event


@router.get("/events", response_model=list[EventResponse])
async def read_events_list(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, le=100),
    # current_user: User = Depends(get_current_user)
    db: AsyncSession = Depends(get_db),
):

    events = await db.execute(
        select(Event)
        .where(Event.owner_id == current_user.id)
        .order_by(Event.id)
        .offset(skip)
        .limit(limit)
    )

    return events.scalars().all()


@router.get("/events/{event_id}", response_model=EventResponse)
async def read_event(
    event_id: int,
    # current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):

    event = await get_event_or_404(event_id, db)

    if event.owner_id != current_user.id and current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to perform this action",
        )

    return event
