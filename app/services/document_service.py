from app.models.document import Document
from fastapi import HTTPException
import fitz
from fastapi import UploadFile, HTTPException
from app.models.document import Document

async def upload_document(db, file: UploadFile, current_user_id: int):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files allowed")
    
    file_bytes = await file.read()
    pdf = fitz.open(stream=file_bytes, filetype="pdf")
    text = ""
    for page in pdf:
        text += page.get_text()
    new_doc = Document(
        filename=file.filename,
        extracted_text=text,
        owner_id=current_user_id
    )
    db.add(new_doc)
    db.commit()
    db.refresh(new_doc)
    return new_doc


def get_user_document(db,current_user_id):
    a=db.query(Document).filter(Document.owner_id==current_user_id).all()
    return a