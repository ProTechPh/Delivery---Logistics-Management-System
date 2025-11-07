from fastapi import APIRouter
from typing import List

from app.models.tracking import TrackingCreate, TrackingResponse
from app.services import tracking_service

router = APIRouter(prefix="/tracking", tags=["tracking"])


@router.post("", response_model=TrackingResponse, status_code=201)
async def create_tracking(tracking: TrackingCreate) -> TrackingResponse:
    return await tracking_service.create_tracking(tracking)


@router.get("/{delivery_id}", response_model=List[TrackingResponse])
async def get_tracking_by_delivery(delivery_id: str) -> List[TrackingResponse]:
    return await tracking_service.get_tracking_by_delivery(delivery_id)


@router.get("/{delivery_id}/latest", response_model=TrackingResponse)
async def get_latest_tracking(delivery_id: str) -> TrackingResponse:
    return await tracking_service.get_latest_tracking(delivery_id)

