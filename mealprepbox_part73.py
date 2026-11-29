# === Stage 73: Add a lightweight HTML report export ===
# Project: MealPrepBox
def export_html_report(plan, path="mealprep_report.html"):
    lines = []
    lines.append("<!DOCTYPE html>")
    lines.append("<html lang='en'><head><meta charset='utf-8'>")
    lines.append("<title>MealPrepBox Report</title>")
    lines.append("<style>body{font-family:sans-serif;margin:2rem;} table{border-collapse:collapse;} td,th{border:1px solid #ccc;padding:6px;text-align:left;} h1{color:#333;}</style>")
    lines.append("</head><body>")
    lines.append("<h1>MealPrepBox Report</h1>")
    lines.append(f"<p>Generated: {plan.generated_at}</p>")
    lines.append("<h2>Batches</h2><table><tr><th>Batch</th><th>Recipe</th><th>Containers</th><th>Per Container</th></tr>")
    for batch in plan.batches:
        lines.append(f"<tr><td>{batch.name}</td><td>{batch.recipe}</td><td>{batch.container_count}</td><td>{batch.per_container}</td></tr>")
    lines.append("</table>")
    lines.append("<h2>Freezer Inventory</h2><table><tr><th>Batch</th><th>Days Left</th></tr>")
    for batch in plan.batches:
        if batch in plan.freezer_inventory:
            lines.append(f"<tr><td>{batch.name}</td><td>{plan.freezer_inventory[batch].days_left}</td></tr>")
    lines.append("</table>")
    lines.append("<h2>Reheating Notes</h2><ul>")
    for batch in plan.batches:
        if batch.reheat_note:
            lines.append(f"<li>{batch.name}: {batch.reheat_note}</li>")
    lines.append("</ul>")
    lines.append("</body></html>")
    with open(path, "w") as f:
        f.write("\n".join(lines))
