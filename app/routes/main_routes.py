from fastapi import APIRouter
from app.controller import main_controller
import json

main_router = APIRouter()


@main_router.get("/health-check")
def health_check():
    return {"msg": "Health Check OK"}


@main_router.get("/generate-response")
async def generate_response():
    section_details = await main_controller.identify_section()
    print(section_details)
    scored_data = await main_controller.call_scorer(resume_json=section_details)
    return json.loads(scored_data)
