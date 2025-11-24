from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime

from database.models import Base

class Device(Base):
    __tablename__ = "devices"

    device_id = Column(String, primary_key=True)
    brand = Column(String, nullable=True)
    model = Column(String, nullable=True)
    # calibration_offset = Column(Integer, default=0)  # in dB

    # Relationship
    fingerprint_samples = relationship("FingerprintSample", back_populates="device")
