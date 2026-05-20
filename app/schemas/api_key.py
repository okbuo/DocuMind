from pydantic import BaseModel

class APIKeyCreate(BaseModel):
    label: str

class APIKeyOut(BaseModel):
    id: int
    key: str
    label: str

    class Config:
        from_attributes = True

