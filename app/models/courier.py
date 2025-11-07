from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum


class CourierStatus(str, Enum):
    AVAILABLE = "available"
    BUSY = "busy"
    OFFLINE = "offline"


class Location(BaseModel):
    latitude: float = Field(..., ge=-90, le=90, description="Latitude coordinate")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude coordinate")


class CourierBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="Courier name")
    phone: str = Field(..., min_length=1, max_length=20, description="Contact phone number")
    email: Optional[str] = Field(None, max_length=100, description="Contact email")
    vehicle_type: Optional[str] = Field(None, max_length=50, description="Vehicle type (e.g., bike, car, truck)")
    vehicle_number: Optional[str] = Field(None, max_length=20, description="Vehicle registration number")


class CourierCreate(CourierBase):
    status: CourierStatus = Field(default=CourierStatus.OFFLINE, description="Initial courier status")
    current_location: Optional[Location] = Field(None, description="Current location coordinates")


class CourierUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    phone: Optional[str] = Field(None, min_length=1, max_length=20)
    email: Optional[str] = Field(None, max_length=100)
    status: Optional[CourierStatus] = None
    vehicle_type: Optional[str] = Field(None, max_length=50)
    vehicle_number: Optional[str] = Field(None, max_length=20)
    current_location: Optional[Location] = None


class CourierResponse(CourierBase):
    id: str = Field(..., description="Courier unique identifier")
    status: CourierStatus = Field(..., description="Current courier status")
    current_location: Optional[Location] = Field(None, description="Current location coordinates")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    
    class Config:
        from_attributes = True

