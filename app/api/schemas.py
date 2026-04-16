from datetime import datetime
from pydantic import BaseModel, Field
from app.models import SourceType


class SourceCreate(BaseModel):
    name: str = Field(..., max_length=255)
    type: SourceType = SourceType.site
    url: str = Field(..., max_length=512)
    enabled: bool = True


class SourceRead(BaseModel):
    id: str
    name: str
    type: SourceType
    url: str
    enabled: bool
    created_at: datetime

    class Config:
        from_attributes = True
