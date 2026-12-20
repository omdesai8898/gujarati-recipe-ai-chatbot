from typing import Optional, List
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from backend.database.session import get_db
from backend.schemas.chat import FavoriteRequest
from backend.schemas.recipe import RecipeResponseSchema
from backend.services.favorite_service import (
    get_user_favorites,
    add_to_favorites,
    remove_from_favorites
)

router = APIRouter(prefix="/api/favorites", tags=["Favorites"])

@router.get("", response_model=List[RecipeResponseSchema])
def get_favorites(session_id: str = Query("default-user"), db: Session = Depends(get_db)):
    """Retrieve all bookmarked favorite recipes."""
    return get_user_favorites(db, session_id=session_id)

@router.post("")
def add_favorite(payload: FavoriteRequest, db: Session = Depends(get_db)):
    """Bookmark a recipe as favorite."""
    return add_to_favorites(db, recipe_id=payload.recipe_id, session_id=payload.session_id or "default-user")

@router.delete("/{recipe_id}")
def delete_favorite(recipe_id: str, session_id: str = Query("default-user"), db: Session = Depends(get_db)):
    """Remove a recipe from favorites."""
    return remove_from_favorites(db, recipe_id=recipe_id, session_id=session_id)
