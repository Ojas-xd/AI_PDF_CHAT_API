from app.schemas.chat import QuestionRequest
from app.models.document import Document
from fastapi import HTTPException
from app.models.chat_history import ChatHistory
from openai import OpenAI
from app.core.config import settings
client = OpenAI(api_key=settings.OPEN_API_KEY)

def ask_question(db,question_data:QuestionRequest,current_user_id:int):
    a=db.query(Document).filter(Document.id==question_data.document_id).first()
    if a is None:
        raise HTTPException(status_code=404,detail="Not found")
    if a.owner_id!=current_user_id:
        raise HTTPException(status_code=403,detail="Not authorized")
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": f"You are a helpful assistant. Answer questions based only on this document: {a.extracted_text}"
            },
            {
                "role": "user",
                "content": question_data.question
            }
        ]
    )
    
    answer = response.choices[0].message.content
    
    chat = ChatHistory(
        user_id=current_user_id,
        document_id=question_data.document_id,
        question=question_data.question,
        answer=answer
    )
    db.add(chat)
    db.commit()
    db.refresh(chat)
    
    return {"answer": answer} 
    