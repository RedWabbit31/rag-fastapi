import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    VECTOR_STORE_PATH: str = os.getenv("VECTOR_STORE_PATH", "faiss_index")

settings = Settings()