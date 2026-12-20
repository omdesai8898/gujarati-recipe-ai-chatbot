from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from backend.database.base import Base

class FavoriteModel(Base):
    __tablename__ = "favorites"

    id = Column(Integer, primary_key=True, autoincrement=True)
    recipe_id = Column(String(64), ForeignKey("recipes.id"), nullable=False, index=True)
    session_id = Column(String(64), nullable=False, default="default-user", index=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "recipe_id": self.recipe_id,
            "session_id": self.session_id,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
