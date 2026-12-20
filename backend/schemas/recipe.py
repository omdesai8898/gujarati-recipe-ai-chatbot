from typing import List, Optional
from pydantic import BaseModel, Field

class IngredientSchema(BaseModel):
    item: str
    quantity: float
    unit: str
    notes: Optional[str] = None
    is_jain_friendly: bool = True
    jain_substitute: Optional[str] = None

class DietarySchema(BaseModel):
    is_vegetarian: bool = True
    is_jain_friendly: bool = False
    is_vegan: bool = False
    has_onion_garlic: bool = False

class RecipeResponseSchema(BaseModel):
    id: str
    english_name: str
    gujarati_name: str
    hindi_name: str
    category: str
    difficulty: str
    prep_time_minutes: int
    cook_time_minutes: int
    serving_size: int
    regional_style: str
    description: str
    image_url: Optional[str] = None
    ingredients: List[IngredientSchema]
    instructions: List[str]
    cooking_tips: List[str]
    variations: List[str] = []
    dietary: DietarySchema

class RecipeListResponse(BaseModel):
    total: int
    recipes: List[RecipeResponseSchema]

class ScaleRecipeRequest(BaseModel):
    target_servings: int = Field(..., ge=1, le=50, description="Target number of servings")

class ScaledIngredient(BaseModel):
    item: str
    original_quantity: float
    scaled_quantity: float
    unit: str
    notes: Optional[str] = None

class ScaledRecipeResponse(BaseModel):
    id: str
    english_name: str
    gujarati_name: str
    original_servings: int
    target_servings: int
    multiplier: float
    ingredients: List[ScaledIngredient]

class IngredientSearchRequest(BaseModel):
    ingredients: List[str]
    is_jain: Optional[bool] = None
    max_prep_time: Optional[int] = None

class IngredientMatchResult(BaseModel):
    recipe: RecipeResponseSchema
    matched_ingredients: List[str]
    missing_ingredients: List[str]
    match_percentage: float

class RecommendRequest(BaseModel):
    meal_type: Optional[str] = None # e.g. "breakfast", "dinner", "snack", "sweet"
    max_prep_time: Optional[int] = None
    difficulty: Optional[str] = None
    dietary: Optional[str] = None # "jain", "vegan", "vegetarian"
    available_ingredients: Optional[List[str]] = None
