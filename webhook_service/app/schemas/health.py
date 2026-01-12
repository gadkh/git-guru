from pydantic import BaseModel, Field

class PingResponse(BaseModel):
    status: str = Field(..., json_schema_extra={"example": "pong"})

class HealthResponse(BaseModel):
    status: str = Field(..., json_schema_extra={"example": "healthy"})
    service_name: str
    version: str
