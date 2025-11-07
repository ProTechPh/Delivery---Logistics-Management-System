from typing import List, Optional
from datetime import datetime
from bson import ObjectId

from app.models.delivery import (
    DeliveryCreate,
    DeliveryUpdate,
    DeliveryStatusUpdate,
    DeliveryResponse,
    DeliveryStatus,
)
from app.utils.exceptions import NotFoundError, BadRequestError
from app.database import get_database


async def create_delivery(delivery_data: DeliveryCreate) -> DeliveryResponse:
    db = get_database()
    
    if delivery_data.courier_id:
        if not ObjectId.is_valid(delivery_data.courier_id):
            raise BadRequestError(f"Invalid courier_id: {delivery_data.courier_id}")
        
        courier = await db.couriers.find_one({"_id": ObjectId(delivery_data.courier_id)})
        if not courier:
            raise NotFoundError("Courier", delivery_data.courier_id)

    if delivery_data.route_id:
        if not ObjectId.is_valid(delivery_data.route_id):
            raise BadRequestError(f"Invalid route_id: {delivery_data.route_id}")
        
        route = await db.routes.find_one({"_id": ObjectId(delivery_data.route_id)})
        if not route:
            raise NotFoundError("Route", delivery_data.route_id)
    
    delivery_dict = delivery_data.model_dump()
    delivery_dict["created_at"] = datetime.utcnow()
    delivery_dict["updated_at"] = datetime.utcnow()
    delivery_dict["delivered_at"] = None
    
    result = await db.deliveries.insert_one(delivery_dict)
    delivery_dict["id"] = str(result.inserted_id)
    
    return DeliveryResponse(**delivery_dict)


async def get_delivery(delivery_id: str) -> DeliveryResponse:
    db = get_database()
    
    if not ObjectId.is_valid(delivery_id):
        raise NotFoundError("Delivery", delivery_id)
    
    delivery = await db.deliveries.find_one({"_id": ObjectId(delivery_id)})
    
    if not delivery:
        raise NotFoundError("Delivery", delivery_id)
    
    delivery["id"] = str(delivery["_id"])
    del delivery["_id"]
    
    return DeliveryResponse(**delivery)


async def get_all_deliveries(
    skip: int = 0,
    limit: int = 100,
    status: Optional[DeliveryStatus] = None,
    courier_id: Optional[str] = None,
) -> List[DeliveryResponse]:
    db = get_database()
    
    query = {}
    if status:
        query["status"] = status.value
    if courier_id:
        if not ObjectId.is_valid(courier_id):
            raise BadRequestError(f"Invalid courier_id: {courier_id}")
        query["courier_id"] = courier_id
    
    cursor = db.deliveries.find(query).skip(skip).limit(limit)
    deliveries = await cursor.to_list(length=limit)
    
    result = []
    for delivery in deliveries:
        delivery["id"] = str(delivery["_id"])
        del delivery["_id"]
        result.append(DeliveryResponse(**delivery))
    
    return result


async def update_delivery(delivery_id: str, delivery_data: DeliveryUpdate) -> DeliveryResponse:
    db = get_database()
    
    if not ObjectId.is_valid(delivery_id):
        raise NotFoundError("Delivery", delivery_id)

    if delivery_data.courier_id:
        if not ObjectId.is_valid(delivery_data.courier_id):
            raise BadRequestError(f"Invalid courier_id: {delivery_data.courier_id}")
        
        courier = await db.couriers.find_one({"_id": ObjectId(delivery_data.courier_id)})
        if not courier:
            raise NotFoundError("Courier", delivery_data.courier_id)

    if delivery_data.route_id:
        if not ObjectId.is_valid(delivery_data.route_id):
            raise BadRequestError(f"Invalid route_id: {delivery_data.route_id}")
        
        route = await db.routes.find_one({"_id": ObjectId(delivery_data.route_id)})
        if not route:
            raise NotFoundError("Route", delivery_data.route_id)
    
    update_dict = delivery_data.model_dump(exclude_unset=True)
    
    if not update_dict:
        return await get_delivery(delivery_id)
    
    update_dict["updated_at"] = datetime.utcnow()
    
    result = await db.deliveries.find_one_and_update(
        {"_id": ObjectId(delivery_id)},
        {"$set": update_dict},
        return_document=True
    )
    
    if not result:
        raise NotFoundError("Delivery", delivery_id)
    
    result["id"] = str(result["_id"])
    del result["_id"]
    
    return DeliveryResponse(**result)


async def update_delivery_status(
    delivery_id: str,
    status_data: DeliveryStatusUpdate,
) -> DeliveryResponse:
    db = get_database()
    
    if not ObjectId.is_valid(delivery_id):
        raise NotFoundError("Delivery", delivery_id)
    
    update_dict = {"status": status_data.status.value, "updated_at": datetime.utcnow()}
    
    if status_data.status == DeliveryStatus.DELIVERED:
        update_dict["delivered_at"] = datetime.utcnow()
    
    result = await db.deliveries.find_one_and_update(
        {"_id": ObjectId(delivery_id)},
        {"$set": update_dict},
        return_document=True
    )
    
    if not result:
        raise NotFoundError("Delivery", delivery_id)
    
    result["id"] = str(result["_id"])
    del result["_id"]
    
    return DeliveryResponse(**result)


async def delete_delivery(delivery_id: str) -> bool:
    db = get_database()
    
    if not ObjectId.is_valid(delivery_id):
        raise NotFoundError("Delivery", delivery_id)
    
    result = await db.deliveries.delete_one({"_id": ObjectId(delivery_id)})
    
    if result.deleted_count == 0:
        raise NotFoundError("Delivery", delivery_id)
    
    return True

