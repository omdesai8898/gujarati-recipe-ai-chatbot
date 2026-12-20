from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, Query, Body
from sqlalchemy.orm import Session
from backend.database.session import get_db
from backend.schemas.recipe import (
    RecipeResponseSchema,
    RecipeListResponse,
    ScaleRecipeRequest,
    ScaledRecipeResponse,
    IngredientSearchRequest,
    IngredientMatchResult,
    RecommendRequest
)
from backend.services.recipe_service import (
    list_recipes,
    get_recipe_by_id,
    search_by_ingredients,
    scale_recipe,
    recommend_recipes
)

router = APIRouter(prefix="/api", tags=["Recipes"])

@router.get("/recipes", response_model=RecipeListResponse)
def get_recipes(
    category: Optional[str] = Query(None, description="Category filter (e.g. Farsan, Mithai, Shaak)"),
    difficulty: Optional[str] = Query(None, description="Difficulty filter (Easy, Medium, Hard)"),
    is_jain: Optional[bool] = Query(None, description="Jain friendly filter"),
    is_vegan: Optional[bool] = Query(None, description="Vegan filter"),
    no_onion_garlic: Optional[bool] = Query(None, description="No onion no garlic filter"),
    max_prep_time: Optional[int] = Query(None, description="Max total time in minutes"),
    search: Optional[str] = Query(None, description="Search keyword"),
    db: Session = Depends(get_db)
):
    recipes = list_recipes(
        db=db,
        category=category,
        difficulty=difficulty,
        is_jain=is_jain,
        is_vegan=is_vegan,
        no_onion_garlic=no_onion_garlic,
        max_prep_time=max_prep_time,
        search=search
    )
    return {"total": len(recipes), "recipes": recipes}

@router.get("/recipes/{recipe_id}", response_model=RecipeResponseSchema)
def get_recipe_detail(recipe_id: str, db: Session = Depends(get_db)):
    recipe = get_recipe_by_id(db, recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail=f"Recipe '{recipe_id}' not found")
    return recipe

@router.get("/search", response_model=RecipeListResponse)
def search_recipes_endpoint(
    q: str = Query(..., min_length=1, description="Search term (English, Gujarati, or Hindi)"),
    category: Optional[str] = Query(None),
    is_jain: Optional[bool] = Query(None),
    db: Session = Depends(get_db)
):
    recipes = list_recipes(
        db=db,
        category=category,
        is_jain=is_jain,
        search=q
    )
    return {"total": len(recipes), "recipes": recipes}

@router.post("/ingredients/search")
def search_by_ingredients_endpoint(
    payload: IngredientSearchRequest,
    db: Session = Depends(get_db)
):
    """Pantry Matcher: find Gujarati recipes matching available ingredients."""
    results = search_by_ingredients(
        db=db,
        user_ingredients=payload.ingredients,
        is_jain=payload.is_jain,
        max_prep_time=payload.max_prep_time
    )
    return {"total_matches": len(results), "matches": results}

@router.post("/recommend", response_model=List[RecipeResponseSchema])
def recommend_recipes_endpoint(
    payload: RecommendRequest,
    db: Session = Depends(get_db)
):
    """Smart Recipe Recommendations based on meal type, diet, and prep time."""
    return recommend_recipes(
        db=db,
        meal_type=payload.meal_type,
        max_prep_time=payload.max_prep_time,
        difficulty=payload.difficulty,
        dietary=payload.dietary,
        available_ingredients=payload.available_ingredients
    )

@router.post("/recipes/scale", response_model=ScaledRecipeResponse)
def scale_recipe_post(
    recipe_id: str = Query(..., description="ID of recipe to scale"),
    target_servings: int = Query(4, ge=1, le=50, description="Target serving size"),
    db: Session = Depends(get_db)
):
    scaled = scale_recipe(db, recipe_id, target_servings)
    if not scaled:
        raise HTTPException(status_code=404, detail=f"Recipe '{recipe_id}' not found")
    return scaled

@router.post("/recipes/{recipe_id}/scale", response_model=ScaledRecipeResponse)
def scale_recipe_by_path(
    recipe_id: str,
    payload: ScaleRecipeRequest,
    db: Session = Depends(get_db)
):
    scaled = scale_recipe(db, recipe_id, payload.target_servings)
    if not scaled:
        raise HTTPException(status_code=404, detail=f"Recipe '{recipe_id}' not found")
    return scaled
