from google import genai
import os
from dotenv import load_dotenv

load_dotenv(".env", override=True)


async def generate_google_client():

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    return client
