from datetime import date, timedelta

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.database import get_db
from app.models import FoodLog, User
from app.schemas.food_log import FoodLogCreate, FoodLogResponse

router = APIRouter(prefix="/food-logs", tags=["Food Diary"])


def _owned_entry(db: Session, food_id: int, user: User) -> FoodLog:
    food = (
        db.query(FoodLog)
        .filter(FoodLog.id == food_id, FoodLog.user_id == user.id)
        .first()
    )
    if not food:
        raise HTTPException(status_code=404, detail="Food entry not found")
    return food


@router.post("/", response_model=FoodLogResponse)
def add_food(
    food_data: FoodLogCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    new_food = FoodLog(
        user_id=user.id,
        food_name=food_data.food_name,
        meal_type=food_data.meal_type,
        quantity_grams=food_data.quantity_grams,
        calories=food_data.calories,
        protein=food_data.protein,
        carbohydrates=food_data.carbohydrates,
        fat=food_data.fat,
        # The client sends its local date so entries land on the day the user sees
        log_date=food_data.log_date or date.today(),
    )
    db.add(new_food)
    db.commit()
    db.refresh(new_food)
    return new_food


@router.get("/", response_model=list[FoodLogResponse])
def get_food_logs(
    log_date: date | None = Query(None, description="Single day, defaults to today"),
    start_date: date | None = Query(None),
    end_date: date | None = Query(None),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    query = db.query(FoodLog).filter(FoodLog.user_id == user.id)

    if start_date or end_date:
        start = start_date or (end_date - timedelta(days=30))
        end = end_date or date.today()
        query = query.filter(FoodLog.log_date >= start, FoodLog.log_date <= end)
    else:
        query = query.filter(FoodLog.log_date == (log_date or date.today()))

    return query.order_by(FoodLog.log_date.desc(), FoodLog.id.desc()).all()


@router.put("/{food_id}", response_model=FoodLogResponse)
def update_food(
    food_id: int,
    food_data: FoodLogCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    food = _owned_entry(db, food_id, user)
    food.food_name = food_data.food_name
    food.meal_type = food_data.meal_type
    food.quantity_grams = food_data.quantity_grams
    food.calories = food_data.calories
    food.protein = food_data.protein
    food.carbohydrates = food_data.carbohydrates
    food.fat = food_data.fat
    if food_data.log_date:
        food.log_date = food_data.log_date
    db.commit()
    db.refresh(food)
    return food


@router.delete("/{food_id}")
def delete_food(
    food_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    db.delete(_owned_entry(db, food_id, user))
    db.commit()
    return {"message": "Food entry deleted successfully"}
