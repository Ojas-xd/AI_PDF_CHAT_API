from pydantic import BaseModel,ConfigDict
from datetime import datetime
class QuestionRequest(BaseModel):
    document_id:int
    question:str
    model_config=ConfigDict(from_attributes=True)
    
class ChatHistoryResponse(BaseModel):
    id:int
    document_id:int
    question:str
    answer:str
    created_at:datetime
    model_config=ConfigDict(from_attributes=True)