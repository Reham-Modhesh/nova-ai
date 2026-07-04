from fastapi import FastAPI
from app.routes.health import router as health_router
from app.routes.analyze import router as analyze_router

app = FastAPI(
    title="NOVA AI API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to NOVA AI 🚀"
    }


app.include_router(health_router)
app.include_router(analyze_router)