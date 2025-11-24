from fastapi import APIRouter, Form, HTTPException
from sqlalchemy import select
from database.postgresql import db_manager
from database.models import Device

router = APIRouter()

@router.post("/device")
async def create_device(
    device_id: str = Form(...),
    brand: str = Form(None),
    model: str = Form(None)
):
    """
    Create a new device.
    If the device already exists, returns an error.
    """
    async with db_manager.get_session() as session:
        async with session.begin():
            # Check if device already exists
            existing_device = await session.scalar(select(Device).where(Device.device_id == device_id))
            if existing_device:
                raise HTTPException(status_code=400, detail=f"Device {device_id} already exists")

            # Create new device
            device = Device(device_id=device_id, brand=brand, model=model)
            session.add(device)

        await session.commit()

    return {
        "status": "success",
        "device_id": device.device_id,
        "brand": device.brand,
        "model": device.model,
        "message": "Device created successfully"
    }
