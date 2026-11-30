from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.database import get_db
from app.models import NutritionProfile, User
from app.schemas.profile import NutritionProfileCreate, NutritionProfileResponse
from app.services.nutrition_calculator import calculate_nutrition

router = APIRouter(prefix="/profile", tags=["Nutrition Profile"])


def _targets(profile_data: NutritionProfileCreate) -> dict:
    try:
        return calculate_nutrition(
            age=profile_data.age,
            gender=profile_data.gender,
            height_cm=profile_data.height_cm,
            weight_kg=profile_data.current_weight_kg,
            activity_level=profile_data.activity_level,
            health_goal=profile_data.health_goal,
        )
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error))


def _apply(profile: NutritionProfile, data: NutritionProfileCreate, results: dict):
    profile.age = data.age
    profile.gender = data.gender
    profile.height_cm = data.height_cm
    profile.current_weight_kg = data.current_weight_kg
    profile.activity_level = data.activity_level
    profile.dietary_preference = data.dietary_preference
    profile.health_goal = data.health_goal
    profile.daily_calorie_target = results["daily_calorie_target"]
    profile.daily_protein_target = results["daily_protein_target"]
    profile.daily_carbs_target = results["daily_carbs_target"]
    profile.daily_fat_target = results["daily_fat_target"]


@router.post("/", response_model=NutritionProfileResponse)
def create_profile(
    profile_data: NutritionProfileCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    if user.profile:
        raise HTTPException(status_code=409, detail="Nutrition profile already exists.")

    results = _targets(profile_data)
    new_profile = NutritionProfile(user_id=user.id)
    _apply(new_profile, profile_data, results)
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)
    return new_profile


@router.get("/", response_model=NutritionProfileResponse)
def get_profile(user: User = Depends(get_current_user)):
    if not user.profile:
        raise HTTPException(status_code=404, detail="Nutrition profile not found.")
    return user.profile


@router.put("/", response_model=NutritionProfileResponse)
def update_profile(
    profile_data: NutritionProfileCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    if not user.profile:
        raise HTTPException(status_code=404, detail="Nutrition profile not found.")

    results = _targets(profile_data)
    _apply(user.profile, profile_data, results)
    db.commit()
    db.refresh(user.profile)
    return user.profile
