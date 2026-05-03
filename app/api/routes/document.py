from fastapi import APIRouter,UploadFile,Depends
from app.services.document_service import upload_document,get_user_document
from app.dependencies import get_current_user
from app.database import get_db
from app.models.user import User
from app.models.document import Document
from sqlalchemy.orm import Session
from app.schemas.document import DocumentResponse

router2=APIRouter(prefix="/documents")

@router2.post("/upload",response_model=DocumentResponse)
async def up(file:UploadFile, db:Session=Depends(get_db),current_user_id:User=Depends(get_current_user)):
    a=await upload_document(db,file,current_user_id.id)
    return a

@router2.get("/do",response_model=list[DocumentResponse])
def getdoc(db:Session=Depends(get_db),current_user_id:User=Depends(get_current_user)):
    a=get_user_document(db,current_user_id.id)
    return a