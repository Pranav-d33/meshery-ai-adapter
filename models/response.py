from typing import Optional

from pydantic import BaseModel

from models.meshery_design import DesignEnvelope


class ChatResponse(BaseModel):
    design: DesignEnvelope
    provider: str
    rawResponse: Optional[str] = None
