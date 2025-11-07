from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum
from app.models.route import Location


class DeliveryStatus(str, Enum):
    PENDING = "pending"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class DeliveryBase(BaseModel):
    pickup_address: Location = Field(..., description="Pickup location")
    delivery_address: Location = Field(..., description="Delivery location")
    recipient_name: str = Field(..., min_length=1, max_length=100, description="Recipient name")
    recipient_phone: str = Field(..., min_length=1, max_length=20, description="Recipient phone number")
    description: Optional[str] = Field(None, max_length=500, description="Delivery description")
    priority: Optional[str] = Field(default="normal", description="Delivery priority (normal, high, urgent)")


class DeliveryCreate(DeliveryBase):
    courier_id: Optional[str] = Field(None, description="Assigned courier ID")
    route_id: Optional[str] = Field(None, description="Assigned route ID")
    status: DeliveryStatus = Field(default=DeliveryStatus.PENDING, description="Initial delivery status")


class DeliveryUpdate(BaseModel):
    pickup_address: Optional[Location] = None
    delivery_address: Optional[Location] = None
    recipient_name: Optional[str] = Field(None, min_length=1, max_length=100)
    recipient_phone: Optional[str] = Field(None, min_length=1, max_length=20)
    description: Optional[str] = Field(None, max_length=500)
    priority: Optional[str] = None
    courier_id: Optional[str] = None
    route_id: Optional[str] = None


class DeliveryStatusUpdate(BaseModel):
    status: DeliveryStatus = Field(..., description="New delivery status")


class DeliveryResponse(DeliveryBase):
    id: str = Field(..., description="Delivery unique identifier")
    status: DeliveryStatus = Field(..., description="Current delivery status")
    courier_id: Optional[str] = Field(None, description="Assigned courier ID")
    route_id: Optional[str] = Field(None, description="Assigned route ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    delivered_at: Optional[datetime] = Field(None, description="Delivery completion timestamp")
    
    class Config:
        from_attributes = True

