from typing import List
from datetime import datetime
from bson import ObjectId

from app.models.tracking import TrackingCreate, TrackingResponse
from app.utils.exceptions import NotFoundError, BadRequestError
from app.database import get_database


async def create_tracking(tracking_data: TrackingCreate) -> TrackingResponse:
    db = get_database()

    if not ObjectId.is_valid(tracking_data.delivery_id):
        raise BadRequestError(f"Invalid delivery_id: {tracking_data.delivery_id}")
    
    delivery = await db.deliveries.find_one({"_id": ObjectId(tracking_data.delivery_id)})
    if not delivery:
        raise NotFoundError("Delivery", tracking_data.delivery_id)

    if not ObjectId.is_valid(tracking_data.courier_id):
        raise BadRequestError(f"Invalid courier_id: {tracking_data.courier_id}")
    
    courier = await db.couriers.find_one({"_id": ObjectId(tracking_data.courier_id)})
    if not courier:
        raise NotFoundError("Courier", tracking_data.courier_id)
    
    tracking_dict = tracking_data.model_dump()
    tracking_dict["timestamp"] = datetime.utcnow()
    
    result = await db.tracking.insert_one(tracking_dict)
    tracking_dict["id"] = str(result.inserted_id)
    
    return TrackingResponse(**tracking_dict)


async def get_tracking_by_delivery(delivery_id: str) -> List[TrackingResponse]:
    db = get_database()
    
    if not ObjectId.is_valid(delivery_id):
        raise NotFoundError("Delivery", delivery_id)

    delivery = await db.deliveries.find_one({"_id": ObjectId(delivery_id)})
    if not delivery:
        raise NotFoundError("Delivery", delivery_id)
    
    cursor = db.tracking.find({"delivery_id": delivery_id}).sort("timestamp", 1)
    tracking_records = await cursor.to_list(length=None)
    
    result = []
    for record in tracking_records:
        record["id"] = str(record["_id"])
        del record["_id"]
        result.append(TrackingResponse(**record))
    
    return result


async def get_latest_tracking(delivery_id: str) -> TrackingResponse:
    db = get_database()
    
    if not ObjectId.is_valid(delivery_id):
        raise NotFoundError("Delivery", delivery_id)

    delivery = await db.deliveries.find_one({"_id": ObjectId(delivery_id)})
    if not delivery:
        raise NotFoundError("Delivery", delivery_id)
    
    record = await db.tracking.find_one(
        {"delivery_id": delivery_id},
        sort=[("timestamp", -1)]
    )
    
    if not record:
        raise NotFoundError("Tracking record", delivery_id)
    
    record["id"] = str(record["_id"])
    del record["_id"]
    
    return TrackingResponse(**record)

