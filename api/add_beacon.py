from fastapi import APIRouter, Form, HTTPException
from sqlalchemy import select
from database.postgresql import db_manager
from database.models import Beacon

router = APIRouter()

@router.post("/beacon")
async def create_beacon(
    beacon_id: str = Form(...),
    x: float = Form(...),
    y: float = Form(...),
    mac_address: str = Form(None),
    uuid: str = Form(None),
    major: int = Form(None),
    minor: int = Form(None),
    tx_power: int = Form(None),
    notes: str = Form(None)
):
    """
    Create a new beacon.
    Returns error if beacon_id already exists.
    """
    async with db_manager.get_session() as session:
        async with session.begin():
            # Check if beacon already exists
            existing_beacon = await session.scalar(select(Beacon).where(Beacon.beacon_id == beacon_id))
            if existing_beacon:
                raise HTTPException(status_code=400, detail=f"Beacon {beacon_id} already exists")

            # Create new beacon
            beacon = Beacon(
                beacon_id=beacon_id,
                x=x,
                y=y,
                mac_address=mac_address,
                uuid=uuid,
                major=major,
                minor=minor,
                tx_power=tx_power,
                notes=notes
            )
            session.add(beacon)

        await session.commit()

    return {
        "status": "success",
        "beacon_id": beacon.beacon_id,
        "x": beacon.x,
        "y": beacon.y,
        "message": "Beacon created successfully"
    }
