from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime

from database.models import Base


class Beacon(Base):
    __tablename__ = "beacons"

    beacon_id = Column(String, primary_key=True)
    mac_address = Column(String, nullable=True)
    uuid = Column(String, nullable=True)
    major = Column(Integer, nullable=True)
    minor = Column(Integer, nullable=True)
    tx_power = Column(Integer, nullable=True)
    notes = Column(String, nullable=True)
    x = Column(Float, nullable=False)
    y = Column(Float, nullable=False)

    # Relationship
    rssi_readings = relationship("RSSIReading", back_populates="beacon")
