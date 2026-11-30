
from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, FoodLog
from app.schemas.food_log import FoodLogCreate, FoodLogResponse

router = APIRouter(
    prefix="/food-logs",
    tags=["Food Diary"]
)


# ADD FOOD
@router.post("/", response_model=FoodLogResponse)
def add_food(
    user_id: int,
    food_data: FoodLogCreate,
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    new_food = FoodLog(
        user_id=user_id,
        food_name=food_data.food_name,
        meal_type=food_data.meal_type,
        quantity_grams=food_data.quantity_grams,
        calories=food_data.calories,
        protein=food_data.protein,
        carbohydrates=food_data.carbohydrates,
        fat=food_data.fat,
        log_date=date.today(),
    )

    db.add(new_food)
    db.commit()
    db.refresh(new_food)

    return new_food


# GET TODAY'S FOOD LOGS
@router.get("/", response_model=list[FoodLogResponse])
def get_food_logs(
    user_id: int,
    db: Session = Depends(get_db),
):
    return (
        db.query(FoodLog)
        .filter(
            FoodLog.user_id == user_id,
            FoodLog.log_date == date.today()
        )
        .order_by(FoodLog.id.desc())
        .all()
    )


# UPDATE FOOD
@router.put("/{food_id}", response_model=FoodLogResponse)
def update_food(
    food_id: int,
    user_id: int,
    food_data: FoodLogCreate,
    db: Session = Depends(get_db),
):
    food = db.query(FoodLog).filter(
        FoodLog.id == food_id,
        FoodLog.user_id == user_id
    ).first()

    if not food:
        raise HTTPException(
            status_code=404,
            detail="Food entry not found"
        )

    food.food_name = food_data.food_name
    food.meal_type = food_data.meal_type
    food.quantity_grams = food_data.quantity_grams
    food.calories = food_data.calories
    food.protein = food_data.protein
    food.carbohydrates = food_data.carbohydrates
    food.fat = food_data.fat

    db.commit()
    db.refresh(food)

    return food


# DELETE FOOD
@router.delete("/{food_id}")
def delete_food(
    food_id: int,
    user_id: int,
    db: Session = Depends(get_db),
):
    food = db.query(FoodLog).filter(
        FoodLog.id == food_id,
        FoodLog.user_id == user_id
    ).first()

    if not food:
        raise HTTPException(
            status_code=404,
            detail="Food entry not found"
        )

    db.delete(food)
    db.commit()

    return {"message": "Food entry deleted successfully"}
