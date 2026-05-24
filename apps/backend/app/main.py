from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.db.database import Base, engine
from app.models import application, user
from app.api.routes import applications, auth

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(applications.router, prefix="/applications", tags=["applications"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])

@app.get("/")
def root():
    return {"message": "JobTrackr API çalışıyor"}

@app.get("/health")
def health():
    return {"status": "ok", "service": "jobtrackr-api"}