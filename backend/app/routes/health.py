from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "api": "NOVA AI",
        "version": "1.0.0"
    }