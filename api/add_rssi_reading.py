from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends
import pandas as pd
from sqlalchemy import select
from database.postgresql import db_manager
from database.models import RSSIReading, Beacon, FingerprintSample

router = APIRouter()

@router.post("/rssi/upload")
async def upload_cleaned_rssi_csv(
    file: UploadFile = File(...),
    sample_id: int = Form(...),
    beacon_id: str = Form(...),
    create_beacon_if_missing: bool = Form(False),
):
    """
    Upload a CSV with raw NRF RSSI readings, clean it, and store in the database.
    """
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="File must be CSV")

    # ----------------------------
    # 1. Read CSV into pandas
    # ----------------------------
    content = await file.read()
    df = pd.read_csv(pd.io.common.BytesIO(content))
    print(f"✅ Successfully loaded file: {file.filename}")
    print(f"🔍 Initial DataFrame shape: {df.shape}")

    # ----------------------------
    # 2. Drop unnecessary columns
    # ----------------------------
    columns_to_drop = ['Timestamp', 'Level']
    df = df.drop(columns=columns_to_drop, errors='ignore')
    print(f"✂️ Dropped columns: {columns_to_drop}")

    # ----------------------------
    # 3. Keep only RSSI rows
    # ----------------------------
    source_filter = 'RSSI'
    df = df[df['Source'] == source_filter]
    print(f"🧹 Filtered rows to keep only Source == '{source_filter}'")
    print(f"📊 Final DataFrame shape: {df.shape}")

    df = df.drop(columns=['Source'], errors='ignore')

    # ----------------------------
    # 4. Clean 'Line' column and convert to numeric
    # ----------------------------
    df['RSSI_Value_dBm'] = df['Line'].str.replace(' dBm', '', regex=False)
    df = df.drop(columns=['Line'], errors='ignore')
    df['RSSI_Value_dBm'] = pd.to_numeric(df['RSSI_Value_dBm'], errors='coerce')
    print(df.head(10))

    # ----------------------------
    # 5. Insert into database
    # ----------------------------
    async with db_manager.get_session() as session:
        async with session.begin():
            # Ensure FingerprintSample exists
            sample = await session.scalar(
                select(FingerprintSample).where(FingerprintSample.sample_id == sample_id)
            )
            if not sample:
                raise HTTPException(status_code=404, detail=f"FingerprintSample {sample_id} not found")

            # Ensure Beacon exists
            beacon = await session.scalar(
                select(Beacon).where(Beacon.beacon_id == beacon_id)
            )
            if not beacon:
                if create_beacon_if_missing:
                    beacon = Beacon(beacon_id=beacon_id)
                    session.add(beacon)
                    await session.flush()
                else:
                    raise HTTPException(status_code=404, detail=f"Beacon {beacon_id} not found")

            # Insert RSSI readings
            inserted_count = 0
            for rssi_value in df['RSSI_Value_dBm'].dropna():
                try:
                    rssi_reading = RSSIReading(
                        sample_id=sample_id,
                        beacon_id=beacon_id,
                        rssi=int(rssi_value)
                    )
                    session.add(rssi_reading)
                    inserted_count += 1
                except Exception:
                    continue

        await session.commit()

    return {
        "status": "success",
        "sample_id": sample_id,
        "beacon_id": beacon_id,
        "total_rssi_points": inserted_count
    }
