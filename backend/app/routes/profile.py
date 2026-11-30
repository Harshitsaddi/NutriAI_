
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, NutritionProfile
from app.schemas.profile import (
    NutritionProfileCreate,
    NutritionProfileResponse,
)
from app.services.nutrition_calculator import calculate_nutrition


router = APIRouter(
    prefix="/profile",
    tags=["Nutrition Profile"]
)


@router.post("/", response_model=NutritionProfileResponse)
def create_profile(
    user_id: int,
    profile_data: NutritionProfileCreate,
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found.")

    existing_profile = db.query(NutritionProfile).filter(
        NutritionProfile.user_id == user_id
    ).first()

    if existing_profile:
        raise HTTPException(
            status_code=409,
            detail="Nutrition profile already exists."
        )

    try:
        results = calculate_nutrition(
            age=profile_data.age,
            gender=profile_data.gender,
            height_cm=profile_data.height_cm,
            weight_kg=profile_data.current_weight_kg,
            activity_level=profile_data.activity_level,
            health_goal=profile_data.health_goal,
        )
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error))

    new_profile = NutritionProfile(
        user_id=user_id,
        age=profile_data.age,
        gender=profile_data.gender,
        height_cm=profile_data.height_cm,
        current_weight_kg=profile_data.current_weight_kg,
        activity_level=profile_data.activity_level,
        dietary_preference=profile_data.dietary_preference,
        health_goal=profile_data.health_goal,
        daily_calorie_target=results["daily_calorie_target"],
        daily_protein_target=results["daily_protein_target"],
        daily_carbs_target=results["daily_carbs_target"],
        daily_fat_target=results["daily_fat_target"],
    )

    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return new_profile


@router.get("/{user_id}", response_model=NutritionProfileResponse)
def get_profile(
    user_id: int,
    db: Session = Depends(get_db),
):
    profile = db.query(NutritionProfile).filter(
        NutritionProfile.user_id == user_id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Nutrition profile not found."
        )

    return profile


@router.put("/{user_id}", response_model=NutritionProfileResponse)
def update_profile(
    user_id: int,
    profile_data: NutritionProfileCreate,
    db: Session = Depends(get_db),
):
    profile = db.query(NutritionProfile).filter(
        NutritionProfile.user_id == user_id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Nutrition profile not found."
        )

    try:
        results = calculate_nutrition(
            age=profile_data.age,
            gender=profile_data.gender,
            height_cm=profile_data.height_cm,
            weight_kg=profile_data.current_weight_kg,
            activity_level=profile_data.activity_level,
            health_goal=profile_data.health_goal,
        )
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error))

    profile.age = profile_data.age
    profile.gender = profile_data.gender
    profile.height_cm = profile_data.height_cm
    profile.current_weight_kg = profile_data.current_weight_kg
    profile.activity_level = profile_data.activity_level
    profile.dietary_preference = profile_data.dietary_preference
    profile.health_goal = profile_data.health_goal

    profile.daily_calorie_target = results["daily_calorie_target"]
    profile.daily_protein_target = results["daily_protein_target"]
    profile.daily_carbs_target = results["daily_carbs_target"]
    profile.daily_fat_target = results["daily_fat_target"]

    db.commit()
    db.refresh(profile)

    return profile
