
from pydantic import BaseModel, ConfigDict, Field
from typing import Optional


class NutritionProfileCreate(BaseModel):
    age: int = Field(gt=0, le=120)
    gender: str
    height_cm: float = Field(gt=0, le=250)
    current_weight_kg: float = Field(gt=0, le=500)

    activity_level: str
    dietary_preference: str
    health_goal: str


class NutritionProfileResponse(BaseModel):
    id: int
    user_id: int

    age: Optional[int] = None
    gender: Optional[str] = None
    height_cm: Optional[float] = None
    current_weight_kg: Optional[float] = None

    activity_level: Optional[str] = None
    dietary_preference: Optional[str] = None
    health_goal: Optional[str] = None

    daily_calorie_target: Optional[float] = None
    daily_protein_target: Optional[float] = None
    daily_carbs_target: Optional[float] = None
    daily_fat_target: Optional[float] = None

    model_config = ConfigDict(from_attributes=True)
