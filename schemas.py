from pydantic import BaseModel

class SpeakerCreate(BaseModel):
    name: str
    email: str


class TalkCreate(BaseModel):
    title: str
    description: str
    speaker_id: int