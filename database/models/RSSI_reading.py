from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime

from database.models import Base

class RSSIReading(Base):
    __tablename__ = "rssi_readings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    sample_id = Column(Integer, ForeignKey("fingerprint_samples.sample_id"))
    beacon_id = Column(String, ForeignKey("beacons.beacon_id"))
    rssi = Column(Integer, nullable=False)

    # Relationships
    sample = relationship("FingerprintSample", back_populates="rssi_readings")
    beacon = relationship("Beacon", back_populates="rssi_readings")