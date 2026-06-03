from google import genai
from app.utils import get_env_variable


async def generate_google_client():

    client = genai.Client(api_key=get_env_variable("GEMINI_API_KEY"))
    return client
