from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class Location(BaseModel):
    latitude: float = Field(..., ge=-90, le=90, description="Latitude coordinate")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude coordinate")
    address: Optional[str] = Field(None, max_length=200, description="Address description")


class RouteBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="Route name")
    waypoints: List[Location] = Field(..., min_items=2, description="List of waypoints (minimum 2)")
    estimated_duration_minutes: Optional[int] = Field(None, ge=0, description="Estimated duration in minutes")
    estimated_distance_km: Optional[float] = Field(None, ge=0, description="Estimated distance in kilometers")


class RouteCreate(RouteBase):
    pass


class RouteUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    waypoints: Optional[List[Location]] = Field(None, min_items=2)
    estimated_duration_minutes: Optional[int] = Field(None, ge=0)
    estimated_distance_km: Optional[float] = Field(None, ge=0)


class RouteResponse(RouteBase):
    id: str = Field(..., description="Route unique identifier")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    
    class Config:
        from_attributes = True

