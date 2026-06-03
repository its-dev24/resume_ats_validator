from dotenv import load_dotenv
import os

load_dotenv(".env", override=True)


def get_env_variable(name: str) -> str:
    return os.getenv(name) or ""
