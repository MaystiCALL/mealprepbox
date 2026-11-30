# === Stage 75: Add a validation report that lists warnings and errors ===
# Project: MealPrepBox
def validate_plan(plan):
    warnings = []
    errors = []
    for batch in plan.get("batches", []):
        name = batch.get("name", "unknown")
        if not batch.get("recipe"):
            errors.append(f"Batch '{name}' has no recipe")
        if not batch.get("servings"):
            warnings.append(f"Batch '{name}' has no servings")
        for container in batch.get("containers", []):
            if not container.get("label"):
                warnings.append(f"Container in batch '{name}' has no label")
            if not container.get("reheat_instructions"):
                warnings.append(f"Container in batch '{name}' is missing reheating notes")
            if container.get("meal_type") == "frozen" and not batch.get("freezer_safe"):
                warnings.append(f"Frozen container in batch '{name}' should be marked freezer_safe")
            if container.get("days_to_freeze", 0) > 21:
                warnings.append(f"Batch '{name}' freezer storage exceeds 21 days")
    for meal in plan.get("meals", []):
        if not meal.get("date"):
            errors.append(f"Meal entry has no date")
        if meal.get("date") and meal.get("date") > datetime.now().date():
            errors.append(f"Meal entry scheduled in the future: {meal['date']}")
    return warnings, errors
