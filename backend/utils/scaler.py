from typing import List, Dict, Any

def round_quantity(val: float) -> float:
    """Format float cleanly to 2 decimal places or clean fractions."""
    rounded = round(val, 2)
    if rounded.is_integer():
        return float(int(rounded))
    # Round to nearest 0.25 if close
    quarter = round(val * 4) / 4
    if abs(val - quarter) < 0.05:
        return quarter
    return rounded

def scale_recipe_ingredients(
    ingredients: List[Dict[str, Any]],
    original_servings: int,
    target_servings: int
) -> List[Dict[str, Any]]:
    """
    Scale recipe ingredients proportionally based on target servings.
    """
    if original_servings <= 0:
        original_servings = 4
    if target_servings <= 0:
        target_servings = 4

    multiplier = target_servings / original_servings
    scaled = []

    for ing in ingredients:
        orig_qty = ing.get("quantity", 1.0)
        new_qty = round_quantity(orig_qty * multiplier)
        scaled.append({
            "item": ing.get("item", ""),
            "original_quantity": orig_qty,
            "scaled_quantity": new_qty,
            "unit": ing.get("unit", ""),
            "notes": ing.get("notes"),
            "is_jain_friendly": ing.get("is_jain_friendly", True),
            "jain_substitute": ing.get("jain_substitute")
        })

    return scaled
