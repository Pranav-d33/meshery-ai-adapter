from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str
    debug: bool = False
