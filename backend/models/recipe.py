import json
from datetime import datetime
from sqlalchemy import Column, String, Integer, Text, Boolean, DateTime
from backend.database.base import Base

class RecipeModel(Base):
    __tablename__ = "recipes"

    id = Column(String(64), primary_key=True, index=True)
    english_name = Column(String(128), nullable=False, index=True)
    gujarati_name = Column(String(128), nullable=False)
    hindi_name = Column(String(128), nullable=False)
    category = Column(String(64), nullable=False, index=True)
    difficulty = Column(String(32), nullable=False)
    prep_time_minutes = Column(Integer, default=15)
    cook_time_minutes = Column(Integer, default=20)
    serving_size = Column(Integer, default=4)
    regional_style = Column(String(64), default="Gujarat Classic")
    description = Column(Text, nullable=False)
    image_url = Column(String(512), nullable=True)

    # JSON stored fields
    ingredients_json = Column(Text, nullable=False)
    instructions_json = Column(Text, nullable=False)
    cooking_tips_json = Column(Text, nullable=False)
    variations_json = Column(Text, nullable=True)
    dietary_json = Column(Text, nullable=False)

    is_vegetarian = Column(Boolean, default=True, index=True)
    is_jain_friendly = Column(Boolean, default=False, index=True)
    is_vegan = Column(Boolean, default=False, index=True)
    has_onion_garlic = Column(Boolean, default=False, index=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "english_name": self.english_name,
            "gujarati_name": self.gujarati_name,
            "hindi_name": self.hindi_name,
            "category": self.category,
            "difficulty": self.difficulty,
            "prep_time_minutes": self.prep_time_minutes,
            "cook_time_minutes": self.cook_time_minutes,
            "serving_size": self.serving_size,
            "regional_style": self.regional_style,
            "description": self.description,
            "image_url": self.image_url,
            "ingredients": json.loads(self.ingredients_json),
            "instructions": json.loads(self.instructions_json),
            "cooking_tips": json.loads(self.cooking_tips_json),
            "variations": json.loads(self.variations_json) if self.variations_json else [],
            "dietary": json.loads(self.dietary_json)
        }
