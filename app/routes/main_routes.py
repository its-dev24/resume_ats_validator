from fastapi import APIRouter

main_router = APIRouter()


@main_router.get("/health-check")
def health_check():
    return {"msg": "Health Check OK"}
