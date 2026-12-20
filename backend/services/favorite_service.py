"""
Favorites Service managing user bookmarked recipes.
"""
from typing import List, Dict, Any
from sqlalchemy.orm import Session
from backend.models.favorite import FavoriteModel
from backend.models.recipe import RecipeModel

def get_user_favorites(db: Session, session_id: str = "default-user") -> List[Dict[str, Any]]:
    favs = db.query(FavoriteModel).filter(FavoriteModel.session_id == session_id).all()
    recipe_ids = [f.recipe_id for f in favs]

    recipes = db.query(RecipeModel).filter(RecipeModel.id.in_(recipe_ids)).all()
    return [r.to_dict() for r in recipes]

def add_to_favorites(db: Session, recipe_id: str, session_id: str = "default-user") -> Dict[str, Any]:
    existing = (
        db.query(FavoriteModel)
        .filter(FavoriteModel.recipe_id == recipe_id, FavoriteModel.session_id == session_id)
        .first()
    )
    if not existing:
        fav = FavoriteModel(recipe_id=recipe_id, session_id=session_id)
        db.add(fav)
        db.commit()
    return {"status": "saved", "recipe_id": recipe_id}

def remove_from_favorites(db: Session, recipe_id: str, session_id: str = "default-user") -> Dict[str, Any]:
    db.query(FavoriteModel).filter(
        FavoriteModel.recipe_id == recipe_id,
        FavoriteModel.session_id == session_id
    ).delete()
    db.commit()
    return {"status": "removed", "recipe_id": recipe_id}
