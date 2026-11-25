# FastAPI app, lifespan, middleware


from contextlib import asynccontextmanager
from fastapi import FastAPI

from . import models  # noqa: F401
from .database import engine, Base
from .routers import auth, events  # noqa: F401


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(title="Event Manager API", lifespan=lifespan)

app.include_router(auth.router)
app.include_router(events.router)
