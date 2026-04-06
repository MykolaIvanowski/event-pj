from fastapi import APIRouter, Depends
from sqlmodel import Session

from database import get_session
from schemas import EventCreate
from crud import create_event, list_events


router = APIrouter(prefix="/events", tags["events"])

@router.post('/')
def push_event(data: EventCreate, session: Session = Depends(get_session),
               user=Depends(lambda: None)):
    user_id = None
    if user:
        user_id  = user.get("sub") or user.get("user_id")

    return create_event(session, data, user_id)

@router.get("/")
def get_all_events(event_type: str | None = None, session: Session = Depends(get_session))
    return list_events(session, event_type)

