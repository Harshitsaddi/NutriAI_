from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class FoodLogCreate(BaseModel):
    food_name: str = Field(min_length=1, max_length=150)
    meal_type: str = Field(min_length=1, max_length=30)
    quantity_grams: float = Field(gt=0)
    calories: float = Field(ge=0)
    protein: float = Field(ge=0)
    carbohydrates: float = Field(ge=0)
    fat: float = Field(ge=0)
    log_date: Optional[date] = None


class FoodLogResponse(BaseModel):
    id: int
    user_id: int
    food_name: str
    meal_type: str
    quantity_grams: float
    calories: float
    protein: float
    carbohydrates: float
    fat: float
    logged_at: Optional[datetime] = None
    log_date: Optional[date] = None

    model_config = ConfigDict(from_attributes=True)
