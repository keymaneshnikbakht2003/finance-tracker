from fastapi import FastAPI
from app.routes import router
from app.models import Base
from app.database import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Finance Tracker API")
app.include_router(router)