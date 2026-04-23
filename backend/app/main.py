import os
from fastapi import FastAPI
from app.db.session import Base, engine
import app.models
from app.api.auth import router as auth_router
from app.api.test import router as test_router
from app.api.admin import router as admin_router
from app.api.residents import router as residents_router
from app.api.medical import router as medical_router
from app.api.medication import router as medication_router
from app.api.notifications import router as notification_router
from app.api.billing import router as billing_router
from fastapi.middleware.cors import CORSMiddleware
from app.api.dashboard import router as dashboard_router

app = FastAPI(title="Joylance API")

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(test_router)
app.include_router(admin_router)
app.include_router(residents_router)
app.include_router(medical_router)
app.include_router(medication_router)
app.include_router(notification_router)
app.include_router(billing_router)
app.include_router(dashboard_router)

@app.get("/")
def root():
    return {"message": "Joylance API running"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)