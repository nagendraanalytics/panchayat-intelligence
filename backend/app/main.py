from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.api.routes import health, gp, chat, subject, analytics, hierarchy
from app.api.routes import map as map_routes

app = FastAPI(title="Gram Panchayat Intelligence API", version="0.5.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, tags=["health"])
app.include_router(gp.router, prefix="/api", tags=["gp"])
app.include_router(chat.router, prefix="/api", tags=["chat"])
app.include_router(map_routes.router, prefix="/api", tags=["map"])
app.include_router(subject.router, prefix="/api", tags=["subject"])
app.include_router(analytics.router, prefix="/api", tags=["analytics"])
app.include_router(hierarchy.router, prefix="/api", tags=["hierarchy"])
