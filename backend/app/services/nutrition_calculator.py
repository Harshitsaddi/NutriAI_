
def calculate_nutrition(
    age: int,
    gender: str,
    height_cm: float,
    weight_kg: float,
    activity_level: str,
    health_goal: str,
):
    # 1. Calculate BMI
    height_m = height_cm / 100

    bmi = weight_kg / (height_m ** 2)

    # 2. Calculate BMR using Mifflin-St Jeor equation
    gender = gender.lower()

    if gender == "male":
        bmr = (
            10 * weight_kg
            + 6.25 * height_cm
            - 5 * age
            + 5
        )

    elif gender == "female":
        bmr = (
            10 * weight_kg
            + 6.25 * height_cm
            - 5 * age
            - 161
        )

    else:
        raise ValueError("Gender must be male or female.")

    # 3. Activity level multipliers
    activity_multipliers = {
        "sedentary": 1.2,
        "lightly_active": 1.375,
        "moderately_active": 1.55,
        "very_active": 1.725,
        "extra_active": 1.9,
    }

    if activity_level not in activity_multipliers:
        raise ValueError("Invalid activity level.")

    # 4. Calculate maintenance calories
    tdee = bmr * activity_multipliers[activity_level]

    # 5. Adjust calories according to health goal
    goal_adjustments = {
        "lose_weight": -400,
        "maintain_weight": 0,
        "gain_weight": 300,
    }

    if health_goal not in goal_adjustments:
        raise ValueError("Invalid health goal.")

    daily_calories = tdee + goal_adjustments[health_goal]

    # Keep estimated target at or above BMR
    daily_calories = max(daily_calories, bmr)

    # 6. Calculate macronutrient targets
    protein = (daily_calories * 0.25) / 4
    carbohydrates = (daily_calories * 0.45) / 4
    fat = (daily_calories * 0.30) / 9

    # 7. Return results
    return {
        "bmi": round(bmi, 2),
        "bmr": round(bmr, 2),
        "maintenance_calories": round(tdee),
        "daily_calorie_target": round(daily_calories),
        "daily_protein_target": round(protein),
        "daily_carbs_target": round(carbohydrates),
        "daily_fat_target": round(fat),
    }
