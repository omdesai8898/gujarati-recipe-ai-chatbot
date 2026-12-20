"""
Chat Service for conversational session management and RAG invocation.
"""
import uuid
import json
from typing import Dict, Any, Optional
from sqlalchemy.orm import Session
from backend.models.chat import ChatSessionModel, ChatMessageModel
from backend.rag.retriever import get_rag_pipeline

def get_or_create_session(db: Session, session_id: Optional[str] = None, initial_title: str = "Gujarati Cooking") -> ChatSessionModel:
    if session_id:
        existing = db.query(ChatSessionModel).filter(ChatSessionModel.id == session_id).first()
        if existing:
            return existing

    new_id = session_id or str(uuid.uuid4())
    session = ChatSessionModel(id=new_id, title=initial_title[:200])
    db.add(session)
    db.commit()
    db.refresh(session)
    return session

def handle_chat_message(
    db: Session,
    message: str,
    session_id: Optional[str] = None,
    language: str = "auto",
    dietary_preference: Optional[str] = None
) -> Dict[str, Any]:
    session = get_or_create_session(db, session_id, initial_title=message[:40])

    # Fetch recent chat history for context
    history_records = (
        db.query(ChatMessageModel)
        .filter(ChatMessageModel.session_id == session.id)
        .order_by(ChatMessageModel.created_at.desc())
        .limit(6)
        .all()
    )
    history_records.reverse()

    history_str = "\n".join(f"{m.role.capitalize()}: {m.content}" for m in history_records)

    # Save user message
    user_msg = ChatMessageModel(
        session_id=session.id,
        role="user",
        content=message,
        language=language
    )
    db.add(user_msg)
    db.commit()

    # Run RAG Pipeline
    rag = get_rag_pipeline()
    rag_result = rag.answer_query(
        query=message,
        session_id=session.id,
        requested_language=language,
        dietary_preference=dietary_preference,
        chat_history=history_str
    )

    # Save assistant message
    bot_msg = ChatMessageModel(
        session_id=session.id,
        role="assistant",
        content=rag_result["message"],
        language=rag_result["detected_language"],
        recipe_references_json=json.dumps(rag_result.get("recipe_cards", []), ensure_ascii=False)
    )
    db.add(bot_msg)
    db.commit()

    return rag_result

def get_chat_history(db: Session, session_id: Optional[str] = None):
    """Retrieve all sessions or messages for a specific session."""
    if session_id:
        messages = (
            db.query(ChatMessageModel)
            .filter(ChatMessageModel.session_id == session_id)
            .order_by(ChatMessageModel.created_at.asc())
            .all()
        )
        return [m.to_dict() for m in messages]
    else:
        sessions = (
            db.query(ChatSessionModel)
            .order_by(ChatSessionModel.updated_at.desc())
            .all()
        )
        return [s.to_dict() for s in sessions]

def clear_chat_history(db: Session, session_id: str):
    db.query(ChatMessageModel).filter(ChatMessageModel.session_id == session_id).delete()
    db.query(ChatSessionModel).filter(ChatSessionModel.id == session_id).delete()
    db.commit()
    return {"status": "cleared", "session_id": session_id}
