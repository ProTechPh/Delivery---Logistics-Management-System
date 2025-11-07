from fastapi import APIRouter, Query
from typing import List

from app.models.courier import CourierCreate, CourierUpdate, CourierResponse
from app.services import courier_service

router = APIRouter(prefix="/couriers", tags=["couriers"])


@router.post("", response_model=CourierResponse, status_code=201)
async def create_courier(courier: CourierCreate) -> CourierResponse:
    return await courier_service.create_courier(courier)


@router.get("", response_model=List[CourierResponse])
async def get_couriers(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
) -> List[CourierResponse]:
    return await courier_service.get_all_couriers(skip=skip, limit=limit)


@router.get("/{courier_id}", response_model=CourierResponse)
async def get_courier(courier_id: str) -> CourierResponse:
    return await courier_service.get_courier(courier_id)


@router.put("/{courier_id}", response_model=CourierResponse)
async def update_courier(
    courier_id: str,
    courier: CourierUpdate,
) -> CourierResponse:
    return await courier_service.update_courier(courier_id, courier)


@router.delete("/{courier_id}", status_code=204)
async def delete_courier(courier_id: str) -> None:
    await courier_service.delete_courier(courier_id)

