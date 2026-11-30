# === Stage 74: Add a snapshot comparison helper for before/after states ===
# Project: MealPrepBox
def snapshot_diff(before, after, ignore=()):
    before = {k: before.get(k) for k in before}
    after = {k: after.get(k) for k in after}
    return {k: (before[k], after[k]) for k in after if k not in ignore}


def summarize_changes(before, after, ignore=()):
    diff = snapshot_diff(before, after, ignore)
    added = [k for k, v in diff.items() if v[1] is not None and v[0] is None]
    removed = [k for k, v in diff.items() if v[1] is None and v[0] is not None]
    changed = [k for k, v in diff.items() if v[0] is not None and v[1] is not None and v[0] != v[1]]
    unchanged = [k for k, v in diff.items() if v[0] is not None and v[1] is not None and v[0] == v[1]]
    return {"added": added, "removed": removed, "changed": changed, "unchanged": unchanged}
