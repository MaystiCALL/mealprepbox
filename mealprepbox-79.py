# === Stage 79: Add a final self-check command that runs validations and demo operations ===
# Project: MealPrepBox
def self_check():
    print("MealPrepBox self-check")
    batch = Batch("Chicken & Rice", servings=4)
    batch.add_recipe({"name": "Grilled Chicken", "grams": 500})
    batch.add_recipe({"name": "Steamed Rice", "grams": 300})
    print("Batch total grams:", batch.total_grams())
    freezer = FreezerInventory()
    freezer.add(batch, "2026-01-01", days=7)
    print("Freezer items:", freezer.item_count())
    print("Reheat Grilled Chicken:", batch.reheat_note("Grilled Chicken"))
    assert batch.total_grams() == 800
    assert freezer.item_count() == 1
    print("All checks passed")
