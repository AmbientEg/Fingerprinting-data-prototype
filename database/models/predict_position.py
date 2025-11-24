# from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
# from sqlalchemy.orm import relationship, declarative_base
# from datetime import datetime
#
# from database.models import Base
#
# class PredictedPosition(Base):
#     __tablename__ = "predicted_positions"
#
#     id = Column(Integer, primary_key=True, autoincrement=True)
#     timestamp = Column(DateTime, default=datetime.utcnow)
#     device_id = Column(String, ForeignKey("devices.device_id"))
#     predicted_x = Column(Float, nullable=False)
#     predicted_y = Column(Float, nullable=False)
#     accuracy_est = Column(Float, nullable=True)  # optional: error estimate
#     method_used = Column(String, nullable=True)  # e.g., knn, mlp, kalman