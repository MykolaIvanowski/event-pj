from pydentic import BaseModel

class EventCreate(BaseModel):
    event_type: str
    payload: dict
