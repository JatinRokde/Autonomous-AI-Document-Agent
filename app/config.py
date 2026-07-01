from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai")
    MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4.1-mini")

settings = Settings()