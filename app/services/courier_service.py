from typing import List
from datetime import datetime
from bson import ObjectId

from app.models.courier import CourierCreate, CourierUpdate, CourierResponse
from app.utils.exceptions import NotFoundError
from app.database import get_database


async def create_courier(courier_data: CourierCreate) -> CourierResponse:
    db = get_database()
    courier_dict = courier_data.model_dump()
    courier_dict["created_at"] = datetime.utcnow()
    courier_dict["updated_at"] = datetime.utcnow()
    
    result = await db.couriers.insert_one(courier_dict)
    courier_dict["id"] = str(result.inserted_id)
    
    return CourierResponse(**courier_dict)


async def get_courier(courier_id: str) -> CourierResponse:
    db = get_database()
    
    if not ObjectId.is_valid(courier_id):
        raise NotFoundError("Courier", courier_id)
    
    courier = await db.couriers.find_one({"_id": ObjectId(courier_id)})
    
    if not courier:
        raise NotFoundError("Courier", courier_id)
    
    courier["id"] = str(courier["_id"])
    del courier["_id"]
    
    return CourierResponse(**courier)


async def get_all_couriers(skip: int = 0, limit: int = 100) -> List[CourierResponse]:
    db = get_database()
    
    cursor = db.couriers.find().skip(skip).limit(limit)
    couriers = await cursor.to_list(length=limit)
    
    result = []
    for courier in couriers:
        courier["id"] = str(courier["_id"])
        del courier["_id"]
        result.append(CourierResponse(**courier))
    
    return result


async def update_courier(courier_id: str, courier_data: CourierUpdate) -> CourierResponse:
    db = get_database()
    
    if not ObjectId.is_valid(courier_id):
        raise NotFoundError("Courier", courier_id)
    
    update_dict = courier_data.model_dump(exclude_unset=True)
    
    if not update_dict:
        return await get_courier(courier_id)
    
    update_dict["updated_at"] = datetime.utcnow()
    
    result = await db.couriers.find_one_and_update(
        {"_id": ObjectId(courier_id)},
        {"$set": update_dict},
        return_document=True
    )
    
    if not result:
        raise NotFoundError("Courier", courier_id)
    
    result["id"] = str(result["_id"])
    del result["_id"]
    
    return CourierResponse(**result)


async def delete_courier(courier_id: str) -> bool:
    db = get_database()
    
    if not ObjectId.is_valid(courier_id):
        raise NotFoundError("Courier", courier_id)
    
    result = await db.couriers.delete_one({"_id": ObjectId(courier_id)})
    
    if result.deleted_count == 0:
        raise NotFoundError("Courier", courier_id)
    
    return True

