import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True, # Pings the server to check if alive (IMPORTANT for serverless db instances that scale to zero)
        "pool_recycle": 300 # Seconds | Recycles the connection automatically to prevent saturation of database connections in case of unused open connections
    }

    # OpenAPI
    SERVERS = [
        {
            "url": os.getenv("API_BASE_URL", "http://localhost:5000"),
            "description": "Default server"
        }
    ]