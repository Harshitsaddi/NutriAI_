from sqlalchemy import Column, Integer, String, Float, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class FoodLog(Base):
    __tablename__ = "food_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    food_name = Column(String(200), nullable=False)
    meal_type = Column(String(30), nullable=False)
    quantity_grams = Column(Float, nullable=False)

    calories = Column(Float, nullable=False)
    protein = Column(Float, default=0)
    carbohydrates = Column(Float, default=0)
    fat = Column(Float, default=0)

    logged_at = Column(DateTime(timezone=True), server_default=func.now())
    log_date = Column(Date, nullable=False, index=True)

    user = relationship("User", back_populates="food_logs")