from typing import List, Optional, Any, Dict
from pydantic import BaseModel, Field

class ChatMessageItem(BaseModel):
    id: Optional[int] = None
    role: str
    content: str
    language: str = "en"
    recipe_references: List[Dict[str, Any]] = []
    created_at: Optional[str] = None

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    session_id: Optional[str] = None
    language: Optional[str] = "auto" # "auto", "gu", "hi", "en"
    dietary_preference: Optional[str] = None # "jain", "vegan", "all"

class ChatResponse(BaseModel):
    session_id: str
    message: str
    detected_language: str
    is_transliterated: bool = False
    transliterated_gujarati: Optional[str] = None
    recipe_cards: List[Dict[str, Any]] = []
    suggestions: List[str] = []

class SessionHistoryResponse(BaseModel):
    session_id: str
    title: str
    language: str
    messages: List[ChatMessageItem]

class FavoriteRequest(BaseModel):
    recipe_id: str
    session_id: Optional[str] = "default-user"
