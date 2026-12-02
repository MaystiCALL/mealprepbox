# === Stage 77: Add type hints to older helper functions that are missing them ===
# Project: MealPrepBox
def calculate_total_meals(batches: list) -> int:
    return sum(len(b["containers"]) for b in batches)


def calculate_total_servings(batches: list, servings_per_meal: int = 1) -> int:
    return calculate_total_meals(batches) * servings_per_meal


def is_freezer_friendly(meal_name: str) -> bool:
    return meal_name.lower() in FREEZER_SAFE_MEALS


def format_freezer_label(meal_name: str, days: int) -> str:
    return f"{meal_name} - Freeze {days}d"


def format_reheat_instructions(meal_name: str, from_freezer: bool) -> str:
    if from_freezer:
        return f"Thaw {meal_name} overnight, then reheat to 165°F"
    return f"Reheat {meal_name} to 165°F"


def calculate_freezer_space_used(inventory: list) -> int:
    return sum(item["quantity"] for item in inventory if item["in_freezer"])


def sort_batches_by_date(batches: list) -> list:
    return sorted(batches, key=lambda b: b["date"])


def filter_freezer_items(inventory: list) -> list:
    return [item for item in inventory if item["in_freezer"]]


def count_remaining_days(inventory: list) -> int:
    return sum(1 for item in inventory if item["expires"] is not None)


def get_meals_needing_reheat(inventory: list) -> list:
    return [item for item in inventory if item["expires"] is not None]


def calculate_meal_cost_per_unit(batches: list, total_cost: float) -> float:
    if not calculate_total_meals(batches):
        return 0.0
    return total_cost / calculate_total_meals(batches)


def validate_batch_date(date_str: str) -> bool:
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except (ValueError, TypeError):
        return False


def merge_inventory(inventory_a: list, inventory_b: list) -> list:
    merged = {item["name"]: item for item in inventory_a}
    for item in inventory_b:
        merged[item["name"]] = item
    return list(merged.values())


def get_meal_names(batches: list) -> list:
    return [b["name"] for b in batches]


def calculate_freezer_utilization(inventory: list) -> float:
    total = calculate_freezer_space_used(inventory)
    freezer_total = sum(item["quantity"] for item in inventory if item["in_freezer"])
    if not freezer_total:
        return 0.0
    return total / freezer_total
