from pydantic import BaseModel, Field
from datetime import datetime


class TrackingCreate(BaseModel):
    delivery_id: str = Field(..., description="Delivery ID")
    courier_id: str = Field(..., description="Courier ID")
    latitude: float = Field(..., ge=-90, le=90, description="Latitude coordinate")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude coordinate")


class TrackingResponse(BaseModel):
    id: str = Field(..., description="Tracking record unique identifier")
    delivery_id: str = Field(..., description="Delivery ID")
    courier_id: str = Field(..., description="Courier ID")
    latitude: float = Field(..., description="Latitude coordinate")
    longitude: float = Field(..., description="Longitude coordinate")
    timestamp: datetime = Field(..., description="Tracking timestamp")
    
    class Config:
        from_attributes = True

