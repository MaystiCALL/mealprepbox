# === Stage 80: Polish user-facing messages, names, and examples for consistency ===
# Project: MealPrepBox
def friendly_label(kind, name=""):
    if kind == "batch":
        return f"Batch {name}" if name else "Batch"
    if kind == "container":
        return f"Container {name}" if name else "Container"
    if kind == "freezer":
        return f"Freezer item {name}" if name else "Freezer item"
    return name or kind


def friendly_note(note):
    if not note:
        return "No reheating instructions provided."
    return note.strip()


def friendly_summary(available, total, frozen, label="meal"):
    if total <= 0:
        return f"There are no {label} ready to reheat."
    if available <= 0:
        return f"You have no {label} in the fridge, but {frozen} are still frozen."
    if frozen <= 0:
        return f"You have {available} {label} ready to reheat."
    return f"You have {available} {label} ready to reheat, and {frozen} frozen."


def friendly_prompt(question, default="yes"):
    if default.lower().startswith("y"):
        hint = "Y/n"
    else:
        hint = "y/N"
    return input(f"{question} [{hint}]: ").strip().lower()


def ask_confirmation(question, default="yes"):
    answer = friendly_prompt(question, default)
    if answer == "":
        answer = default
    return answer in ("y", "yes")
