from fastapi import APIRouter
from app.controller import identify_section

main_router = APIRouter()


@main_router.get("/health-check")
def health_check():
    return {"msg": "Health Check OK"}


@main_router.get("/generate-response")
async def generate_response():
    section_details = await identify_section()
    print(section_details)
