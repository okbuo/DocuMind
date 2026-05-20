from pydantic import BaseModel
from datetime import datetime

class DocumentCreate(BaseModel):
    filename: str
    file_content: bytes

class DocumentOut(BaseModel):
    id: int
    filename: str
    status: str
    created_at: datetime
    extracted_text: str | None
    summary: str | None

    class Config:
        from_attributes = True

