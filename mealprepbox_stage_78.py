# === Stage 78: Refactor one large function into smaller helpers while preserving behavior ===
# Project: MealPrepBox
def split_container_recipe(name, recipe):
    """Return a per-container recipe dict for one batch."""
    servings = recipe.get("servings", 1)
    per_container = {
        "name": name,
        "recipe": recipe,
        "servings": servings,
        "containers": servings,
        "recipe_per_container": recipe,
    }
    return per_container


def build_batch(name, recipe, servings):
    """Create a batch entry from a recipe and container count."""
    batch = {
        "name": name,
        "recipe": recipe,
        "servings": servings,
        "containers": servings,
        "reheating_notes": recipe.get("reheating_notes", ""),
    }
    return batch


def scale_recipe(recipe, factor):
    """Scale recipe quantities by a numeric factor."""
    scaled = {}
    for key, value in recipe.items():
        if isinstance(value, (int, float)):
            scaled[key] = round(value * factor, 2)
        else:
            scaled[key] = value
    return scaled


def add_to_freezer(batch, freezer, shelf_life_days):
    """Add a batch to the freezer inventory with expiry tracking."""
    freezer_entry = {
        "name": batch["name"],
        "containers": batch["containers"],
        "added_date": _current_date(),
        "shelf_life_days": shelf_life_days,
        "expires_date": _add_days(_current_date(), shelf_life_days),
    }
    freezer.append(freezer_entry)
    return freezer_entry


def _current_date():
    """Return today's date as YYYY-MM-DD."""
    from datetime import date
    return date.today().isoformat()


def _add_days(start_date, days):
    """Add a number of days to a date string and return the result."""
    from datetime import date, timedelta
    start = date.fromisoformat(start_date)
    return (start + timedelta(days=days)).isoformat()
