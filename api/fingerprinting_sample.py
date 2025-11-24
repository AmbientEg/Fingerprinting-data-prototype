from fastapi import APIRouter, Form
from datetime import datetime
from sqlalchemy import select
from database.postgresql import db_manager
from database.models import FingerprintSample, Device

router = APIRouter()

@router.post("/fingerprint")
async def create_fingerprint_sample(
    device_id: str = Form(...),
    brand: str = Form(None),
    model: str = Form(None),
    x: float = Form(...),
    y: float = Form(...),
    room: str = Form(None),
    notes: str = Form(None),
):
    """
    Persist a fingerprint sample.
    Timestamp is automatically set to current date and time.
    Creates a device if it does not exist.
    """
    async with db_manager.get_session() as session:
        async with session.begin():
            # ----------------------------
            # Ensure Device exists
            # ----------------------------
            device = await session.scalar(select(Device).where(Device.device_id == device_id))
            if not device:
                device = Device(device_id=device_id, brand=brand, model=model)
                session.add(device)
                await session.flush()  # ensure device exists before sample

            # ----------------------------
            # Create FingerprintSample
            # ----------------------------
            sample = FingerprintSample(
                device_id=device_id,
                x=x,
                y=y,
                room=room,
                notes=notes,
                timestamp=datetime.utcnow()
            )
            session.add(sample)

        await session.commit()

    return {
        "status": "success",
        "device_id": device.device_id,
        "sample_id": sample.sample_id,
        "message": "Fingerprint sample and device saved successfully"
    }
