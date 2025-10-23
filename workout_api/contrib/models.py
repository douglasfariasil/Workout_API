from uuid import uuid4

from sqlalchemy import UUID, String, DateTime, func
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column

from workout_api.contrib.repository.base import Base

class BaseModel(Base):
    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), default=uuid4, primary_key=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now())



