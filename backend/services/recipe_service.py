"""
Recipe Service handling recipe CRUD, pantry ingredient matching,
recommendations, and serving size calculations.
"""
import os
import json
from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session
from backend.models.recipe import RecipeModel
from backend.utils.scaler import scale_recipe_ingredients
from backend.rag.vector_store import get_vector_store

def seed_recipes_if_empty(db: Session):
    """Seed the database with the 30 authentic recipes if table is empty."""
    count = db.query(RecipeModel).count()
    if count >= 30:
        return

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json_path = os.path.join(base_dir, "datasets", "recipes.json")

    if not os.path.exists(json_path):
        return

    with open(json_path, "r", encoding="utf-8") as f:
        recipes_data = json.load(f)

    for r in recipes_data:
        existing = db.query(RecipeModel).filter(RecipeModel.id == r["id"]).first()
        if existing:
            continue

        dietary = r.get("dietary", {})
        model = RecipeModel(
            id=r["id"],
            english_name=r["english_name"],
            gujarati_name=r["gujarati_name"],
            hindi_name=r["hindi_name"],
            category=r["category"],
            difficulty=r["difficulty"],
            prep_time_minutes=r.get("prep_time_minutes", 15),
            cook_time_minutes=r.get("cook_time_minutes", 20),
            serving_size=r.get("serving_size", 4),
            regional_style=r.get("regional_style", "Gujarat Classic"),
            description=r["description"],
            image_url=r.get("image_url"),
            ingredients_json=json.dumps(r.get("ingredients", []), ensure_ascii=False),
            instructions_json=json.dumps(r.get("instructions", []), ensure_ascii=False),
            cooking_tips_json=json.dumps(r.get("cooking_tips", []), ensure_ascii=False),
            variations_json=json.dumps(r.get("variations", []), ensure_ascii=False),
            dietary_json=json.dumps(dietary, ensure_ascii=False),
            is_vegetarian=dietary.get("is_vegetarian", True),
            is_jain_friendly=dietary.get("is_jain_friendly", False),
            is_vegan=dietary.get("is_vegan", False),
            has_onion_garlic=dietary.get("has_onion_garlic", False)
        )
        db.add(model)

    db.commit()
    print(f"[RecipeService] Seeded authentic recipes into SQLite database.")

def list_recipes(
    db: Session,
    category: Optional[str] = None,
    difficulty: Optional[str] = None,
    is_jain: Optional[bool] = None,
    is_vegan: Optional[bool] = None,
    no_onion_garlic: Optional[bool] = None,
    max_prep_time: Optional[int] = None,
    search: Optional[str] = None
) -> List[Dict[str, Any]]:
    query = db.query(RecipeModel)

    if category and category.lower() != "all":
        query = query.filter(RecipeModel.category.ilike(f"%{category}%"))
    if difficulty and difficulty.lower() != "all":
        query = query.filter(RecipeModel.difficulty.ilike(difficulty))
    if is_jain:
        query = query.filter(RecipeModel.is_jain_friendly == True)
    if is_vegan:
        query = query.filter(RecipeModel.is_vegan == True)
    if no_onion_garlic:
        query = query.filter(RecipeModel.has_onion_garlic == False)
    if max_prep_time:
        query = query.filter((RecipeModel.prep_time_minutes + RecipeModel.cook_time_minutes) <= max_prep_time)

    recipes = query.all()
    results = [r.to_dict() for r in recipes]

    if search and search.strip():
        s = search.lower().strip()
        results = [
            r for r in results
            if s in r["english_name"].lower()
            or s in r["gujarati_name"].lower()
            or s in r["hindi_name"].lower()
            or s in r["description"].lower()
            or any(s in ing["item"].lower() for ing in r["ingredients"])
        ]

    return results

def get_recipe_by_id(db: Session, recipe_id: str) -> Optional[Dict[str, Any]]:
    recipe = db.query(RecipeModel).filter(RecipeModel.id == recipe_id).first()
    return recipe.to_dict() if recipe else None

def search_by_ingredients(
    db: Session,
    user_ingredients: List[str],
    is_jain: Optional[bool] = None,
    max_prep_time: Optional[int] = None
) -> List[Dict[str, Any]]:
    """
    Matches recipes based on pantry ingredients entered by the user.
    Calculates match percentage and lists matched and missing ingredients.
    """
    clean_pantry = [ing.lower().strip() for ing in user_ingredients if ing.strip()]
    if not clean_pantry:
        return []

    all_recipes = list_recipes(db, is_jain=is_jain, max_prep_time=max_prep_time)
    matched_results = []

    for rec in all_recipes:
        recipe_ing_names = [i["item"].lower() for i in rec["ingredients"]]
        matched = []
        missing = []

        for r_ing in recipe_ing_names:
            # Check if any user ingredient is contained in the recipe ingredient
            if any(p in r_ing for p in clean_pantry):
                matched.append(r_ing)
            else:
                missing.append(r_ing)

        # Match score is based on how many user pantry ingredients matched this recipe
        pantry_hits = sum(1 for p in clean_pantry if any(p in r_ing for r_ing in recipe_ing_names))
        if pantry_hits > 0:
            match_ratio = round((pantry_hits / len(clean_pantry)) * 100, 1)
            matched_results.append({
                "recipe": rec,
                "matched_ingredients": matched,
                "missing_ingredients": missing[:5],
                "match_percentage": match_ratio,
                "pantry_hits": pantry_hits
            })

    # Sort descending by match percentage and pantry hits
    matched_results.sort(key=lambda x: (x["match_percentage"], x["pantry_hits"]), reverse=True)
    return matched_results

def scale_recipe(
    db: Session,
    recipe_id: str,
    target_servings: int
) -> Optional[Dict[str, Any]]:
    recipe = get_recipe_by_id(db, recipe_id)
    if not recipe:
        return None

    orig_servings = recipe.get("serving_size", 4)
    scaled_ingredients = scale_recipe_ingredients(
        recipe.get("ingredients", []),
        orig_servings,
        target_servings
    )

    return {
        "id": recipe["id"],
        "english_name": recipe["english_name"],
        "gujarati_name": recipe["gujarati_name"],
        "original_servings": orig_servings,
        "target_servings": target_servings,
        "multiplier": round(target_servings / orig_servings, 2),
        "ingredients": scaled_ingredients
    }

def recommend_recipes(
    db: Session,
    meal_type: Optional[str] = None,
    max_prep_time: Optional[int] = None,
    difficulty: Optional[str] = None,
    dietary: Optional[str] = None,
    available_ingredients: Optional[List[str]] = None
) -> List[Dict[str, Any]]:
    """Smart recipe recommendations based on context."""
    is_jain = (dietary == "jain")
    is_vegan = (dietary == "vegan")

    category_map = {
        "breakfast": ["Farsan", "Breakfast", "Rotli & Breads"],
        "dinner": ["Shaak & Curries", "Main Course", "Dal & Kadhi", "Rotli & Breads"],
        "lunch": ["Main Course", "Shaak & Curries", "Kathiyawadi", "Dal & Kadhi"],
        "snack": ["Farsan", "Snack"],
        "sweet": ["Mithai"]
    }

    recipes = list_recipes(
        db,
        difficulty=difficulty,
        is_jain=is_jain,
        is_vegan=is_vegan,
        max_prep_time=max_prep_time
    )

    if meal_type and meal_type.lower() in category_map:
        target_cats = category_map[meal_type.lower()]
        recipes = [r for r in recipes if any(c.lower() in r["category"].lower() for c in target_cats)]

    if available_ingredients:
        # Boost recipes matching available ingredients
        pantry = [i.lower().strip() for i in available_ingredients]
        for r in recipes:
            r["score"] = sum(1 for p in pantry if any(p in ing["item"].lower() for ing in r["ingredients"]))
        recipes.sort(key=lambda x: x.get("score", 0), reverse=True)

    return recipes[:6]
