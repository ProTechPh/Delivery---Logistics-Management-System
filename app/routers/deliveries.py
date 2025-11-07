from fastapi import APIRouter, Query
from typing import List, Optional

from app.models.delivery import (
    DeliveryCreate,
    DeliveryUpdate,
    DeliveryStatusUpdate,
    DeliveryResponse,
    DeliveryStatus,
)
from app.services import delivery_service

router = APIRouter(prefix="/deliveries", tags=["deliveries"])


@router.post("", response_model=DeliveryResponse, status_code=201)
async def create_delivery(delivery: DeliveryCreate) -> DeliveryResponse:
    return await delivery_service.create_delivery(delivery)


@router.get("", response_model=List[DeliveryResponse])
async def get_deliveries(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
    status: Optional[DeliveryStatus] = Query(None, description="Filter by delivery status"),
    courier_id: Optional[str] = Query(None, description="Filter by courier ID"),
) -> List[DeliveryResponse]:
    return await delivery_service.get_all_deliveries(
        skip=skip,
        limit=limit,
        status=status,
        courier_id=courier_id,
    )


@router.get("/{delivery_id}", response_model=DeliveryResponse)
async def get_delivery(delivery_id: str) -> DeliveryResponse:
    return await delivery_service.get_delivery(delivery_id)


@router.put("/{delivery_id}", response_model=DeliveryResponse)
async def update_delivery(
    delivery_id: str,
    delivery: DeliveryUpdate,
) -> DeliveryResponse:
    return await delivery_service.update_delivery(delivery_id, delivery)


@router.patch("/{delivery_id}/status", response_model=DeliveryResponse)
async def update_delivery_status(
    delivery_id: str,
    status: DeliveryStatusUpdate,
) -> DeliveryResponse:
    return await delivery_service.update_delivery_status(delivery_id, status)


@router.delete("/{delivery_id}", status_code=204)
async def delete_delivery(delivery_id: str) -> None:
    await delivery_service.delete_delivery(delivery_id)

