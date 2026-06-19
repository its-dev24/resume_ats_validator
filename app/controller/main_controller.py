from app.llm.google import generate_google_client
from app.utils import get_env_variable
from app.prompts import static_prompt


async def identify_section():
    """
    This function does an LLM call with the Resume content to identify sections
    """
    client = await generate_google_client()
    response = client.models.generate_content(
        model=get_env_variable(name="GEMINI_SECTION_MODEL"),
        contents=f""""{static_prompt.RESUME_IDENTIFY_SECTION_PROMPT} \n
        GAUTHAM KRISHNA
9847553597 ⋄ gauthamks2401@gmail.com ⋄ github.com/its-dev24 ⋄ linkedin.com/in/gautham2401/
WORK EXPERIENCE
Deloitte Jan 2025 – Present
Backend Developer (Product Team) Bangalore, Karnataka
· Backend developer for a GenAI-powered product focused on automating SDLC artifact generation (User
Stories, FDD) using LLMs.
· Built and maintained scalable RESTful APIs using FastAPI with SQLAlchemy and PostgreSQL as the
primary backend.
· Actively working on serverless orchestration using AWS Step Functions and AWS Lambda for GenAI
workflow automation.
· Implemented secure authentication and authorization using OAuth2 and JWT, and contributed to product
UI using React.
PROJECTS
AI ChatBot with RAG
Python FastAPI , Streamlit , AWS Bedrock, PostgreSQL
· Built a context aware AI chatbot with RAG capabilities using AWS Bedrock, FastAPI and PostgreSQL.
Task Manager API 2024
FastAPI
· Built backend system for task CRUD operations, secured endpoints with JWT authentication, and
documented APIs with Swagger.
MCA E-Learn
Node.js, MongoDB
· Developed backend services supporting 50+ active users, enabling resource sharing and academic notifications.
EDUCATION
College of Engineering, Trivandrum
Master of Computer Applications, Trivandrum, Kerala
Mahatma Gandhi University
Bachelor of Computer Applications, Ernakulam, Kerala
TECHNICAL SKILLS & CERTIFICATIONS
Backend: FastAPI, Node.js, Express.js
Languages: Python, Java, JavaScript
Databases: PostgreSQL, Aurora, MySQL
Cloud & Tools: AWS Lambda,
Amazon Bedrock, Docker
Security: OAuth2, JWT
Other: REST API Design, RAG,
Certifications:
Complete JavaScript Course (2023)
Java 17 Masterclass (2023)
Ultimate React Course (2025)
ACTIVITIES
Python Course Instructor (2023) – Taught beginner–intermediate Python to 30+ learners, designing
exercises and hands-on labs.
        """,
    )
    response_data: str = response.text or ""
    return response_data


async def call_scorer(resume_json: str):
    # TODO
    # Add the logic to score the resume based on sections
    client = await generate_google_client()
    response = client.models.generate_content(
        model=get_env_variable(name="GEMINI_SECTION_MODEL"),
        contents=f"{static_prompt.RESUME_SCORER_PROMPT} {resume_json}",
    )

    response_data: str = response.text or ""
    return response_data
