# routes/chat.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.services.ai_service import ask_question
from app.schemas.chat import QuestionRequest, ChatHistoryResponse
from app.models.chat_history import ChatHistory

router3 = APIRouter(prefix="/chat")

@router3.post("/ask")
def ask(question_data: QuestionRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return ask_question(db, question_data, current_user.id)

@router3.get("/history", response_model=list[ChatHistoryResponse])
def history(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    chats = db.query(ChatHistory).filter(ChatHistory.user_id == current_user.id).all()
    return chats