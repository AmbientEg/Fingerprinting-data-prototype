from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime

from database.models import Base

class FingerprintSample(Base):
    __tablename__ = "fingerprint_samples"

    sample_id = Column(Integer, primary_key=True, autoincrement=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    device_id = Column(String, ForeignKey("devices.device_id"))
    x = Column(Float, nullable=False)
    y = Column(Float, nullable=False)
    room = Column(String, nullable=True)
    notes = Column(String, nullable=True)

    # Relationships
    device = relationship("Device", back_populates="fingerprint_samples")
    rssi_readings = relationship("RSSIReading", back_populates="sample", cascade="all, delete-orphan")

# timestamp,device_id,x,y,orientation_deg,height_m,room,notes,B1_rssi,B2_rssi,B3_rssi,B4_rssi,B5_rssi[,B6_rssi]