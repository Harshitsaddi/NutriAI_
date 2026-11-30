
from fastapi import APIRouter, Query

from app.services.food_nutrition import search_foods

router = APIRouter(prefix="/foods", tags=["Food Database"])


@router.get("/search")
def search_food_database(
    q: str = Query(..., min_length=1, description="Food name to search")
):
    results = search_foods(q)

    return {
        "query": q,
        "count": len(results),
        "foods": results
    }
