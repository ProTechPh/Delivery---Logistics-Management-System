from fastapi import APIRouter, Query
from typing import List

from app.models.route import RouteCreate, RouteUpdate, RouteResponse
from app.services import route_service

router = APIRouter(prefix="/routes", tags=["routes"])


@router.post("", response_model=RouteResponse, status_code=201)
async def create_route(route: RouteCreate) -> RouteResponse:
    return await route_service.create_route(route)


@router.get("", response_model=List[RouteResponse])
async def get_routes(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
) -> List[RouteResponse]:
    return await route_service.get_all_routes(skip=skip, limit=limit)


@router.get("/{route_id}", response_model=RouteResponse)
async def get_route(route_id: str) -> RouteResponse:
    return await route_service.get_route(route_id)


@router.put("/{route_id}", response_model=RouteResponse)
async def update_route(
    route_id: str,
    route: RouteUpdate,
) -> RouteResponse:
    return await route_service.update_route(route_id, route)


@router.delete("/{route_id}", status_code=204)
async def delete_route(route_id: str) -> None:
    await route_service.delete_route(route_id)

