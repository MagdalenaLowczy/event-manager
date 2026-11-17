#model SQLAlchemy

from datetime import datetime, timezone
from sqlalchemy import String, Boolean, DateTime,Text
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base

