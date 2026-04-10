from pydantic import BaseModel

class MyAction(BaseModel):
    reply: str

class MyObservation(BaseModel):
    email: str
    expected_intent: str