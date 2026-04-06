from sqlmodel import Session, select
from models import Event
from schemas import EventCreate
import json


def create_event(session: Session, data: EventCreate, user_id: int | None):
    event = Event(event_type=data.event_type,  payload=json.dumps(data.payload),
                  user_id=user_id)

    session.add(event)
    session.commit()
    session.refresh(event)

    return event

def list_events(session: Session, event_type: str| None = None):
    query = select(Event)
    if event_type:
        query = query.where(Event.event_type == event_type == event_type)
    return session.exec(query).all()