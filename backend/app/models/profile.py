from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class NutritionProfile(Base):
    __tablename__ = "nutrition_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)

    age = Column(Integer, nullable=True)
    gender = Column(String(30), nullable=True)
    height_cm = Column(Float, nullable=True)
    current_weight_kg = Column(Float, nullable=True)

    activity_level = Column(String(50), nullable=True)
    dietary_preference = Column(String(50), nullable=True)
    health_goal = Column(String(50), nullable=True)

    daily_calorie_target = Column(Float, nullable=True)
    daily_protein_target = Column(Float, nullable=True)
    daily_carbs_target = Column(Float, nullable=True)
    daily_fat_target = Column(Float, nullable=True)

    user = relationship("User", back_populates="profile")