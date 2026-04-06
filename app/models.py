from sqlmodel import SQLModel, Field
from typing import Optional
import datetime


class Event(SQLModel, table=True):
    id : Optional[int] = Field(default=None, primery_key=True)
    event_type: str
    payload: str
    create_at: datetime.datetime = Field(default_factory=datetime.datetime.utcnow)
    user_id: Optional[int] = None