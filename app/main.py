from fastapi import FastAPI
from app.database import Base, engine
from app.models import user, document, chat_history
from app.api.routes.auth import router
from app.api.routes.document import router2
from app.api.routes.chat import router3

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI PDF API")
print(app.routes)
app.include_router(router)
app.include_router(router2)
app.include_router(router3)

@app.get("/")
def root():
    return {"message": "Server is running"}