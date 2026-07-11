from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.health import router as health_router
from app.routes.analyze import router as analyze_router
from app.routes.history import router as history_router
from app.routes.analyze_launch import router as analyze_launch_router


app = FastAPI(
    title="NOVA AI API",
    version="2.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(health_router)


app.include_router(analyze_router)
app.include_router(history_router)


app.include_router(analyze_launch_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to NOVA AI 🚀",
        "version": "2.0.0",
    }