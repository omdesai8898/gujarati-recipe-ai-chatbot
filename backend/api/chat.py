from typing import Optional, List
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from backend.database.session import get_db
from backend.schemas.chat import ChatRequest, ChatResponse
from backend.services.chat_service import handle_chat_message, get_chat_history, clear_chat_history

router = APIRouter(prefix="/api/chat", tags=["Chat"])

@router.post("", response_model=ChatResponse)
def chat_endpoint(payload: ChatRequest, db: Session = Depends(get_db)):
    """
    Multilingual AI Chatbot endpoint powered by RAG and FAISS.
    Accepts queries in Gujarati, Hindi, English, and Romanized Gujarati.
    """
    return handle_chat_message(
        db=db,
        message=payload.message,
        session_id=payload.session_id,
        language=payload.language or "auto",
        dietary_preference=payload.dietary_preference
    )

@router.get("/history")
def chat_history_endpoint(session_id: Optional[str] = Query(None), db: Session = Depends(get_db)):
    """
    Retrieve previous chat conversations or messages for a given session.
    """
    return get_chat_history(db=db, session_id=session_id)

@router.delete("/history/{session_id}")
def clear_chat_endpoint(session_id: str, db: Session = Depends(get_db)):
    """
    Clear conversation history for a given session.
    """
    return clear_chat_history(db=db, session_id=session_id)
