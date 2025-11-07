from typing import List
from datetime import datetime
from bson import ObjectId

from app.models.route import RouteCreate, RouteUpdate, RouteResponse
from app.utils.exceptions import NotFoundError
from app.database import get_database


async def create_route(route_data: RouteCreate) -> RouteResponse:
    db = get_database()
    route_dict = route_data.model_dump()
    route_dict["created_at"] = datetime.utcnow()
    route_dict["updated_at"] = datetime.utcnow()
    
    result = await db.routes.insert_one(route_dict)
    route_dict["id"] = str(result.inserted_id)
    
    return RouteResponse(**route_dict)


async def get_route(route_id: str) -> RouteResponse:
    db = get_database()
    
    if not ObjectId.is_valid(route_id):
        raise NotFoundError("Route", route_id)
    
    route = await db.routes.find_one({"_id": ObjectId(route_id)})
    
    if not route:
        raise NotFoundError("Route", route_id)
    
    route["id"] = str(route["_id"])
    del route["_id"]
    
    return RouteResponse(**route)


async def get_all_routes(skip: int = 0, limit: int = 100) -> List[RouteResponse]:
    db = get_database()
    
    cursor = db.routes.find().skip(skip).limit(limit)
    routes = await cursor.to_list(length=limit)
    
    result = []
    for route in routes:
        route["id"] = str(route["_id"])
        del route["_id"]
        result.append(RouteResponse(**route))
    
    return result


async def update_route(route_id: str, route_data: RouteUpdate) -> RouteResponse:
    db = get_database()
    
    if not ObjectId.is_valid(route_id):
        raise NotFoundError("Route", route_id)
    
    update_dict = route_data.model_dump(exclude_unset=True)
    
    if not update_dict:
        return await get_route(route_id)
    
    update_dict["updated_at"] = datetime.utcnow()
    
    result = await db.routes.find_one_and_update(
        {"_id": ObjectId(route_id)},
        {"$set": update_dict},
        return_document=True
    )
    
    if not result:
        raise NotFoundError("Route", route_id)
    
    result["id"] = str(result["_id"])
    del result["_id"]
    
    return RouteResponse(**result)


async def delete_route(route_id: str) -> bool:
    db = get_database()
    
    if not ObjectId.is_valid(route_id):
        raise NotFoundError("Route", route_id)
    
    result = await db.routes.delete_one({"_id": ObjectId(route_id)})
    
    if result.deleted_count == 0:
        raise NotFoundError("Route", route_id)
    
    return True

