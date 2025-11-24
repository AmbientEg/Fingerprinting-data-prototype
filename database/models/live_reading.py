# from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
# from sqlalchemy.orm import relationship, declarative_base
# from datetime import datetime
#
# from database.models import Base
#
# class LiveReading(Base):
#     __tablename__ = "live_readings"
#
#     id = Column(Integer, primary_key=True, autoincrement=True)
#     timestamp = Column(DateTime, default=datetime.utcnow)
#     device_id = Column(String, ForeignKey("devices.device_id"))
#     beacon_id = Column(String, ForeignKey("beacons.beacon_id"))
#     rssi = Column(Integer, nullable=False)