from dotenv import load_dotenv
import os

# 讀取當前目錄下的 .env
load_dotenv()

class Config:

    # Database
    DB_USERNAME = os.environ.get("DB_USER")
    DB_PASSWORD = os.environ.get("DB_PASSWORD")
    DB_HOST = os.environ.get("DB_HOST", 5432)
    DB_PORT = int(os.environ.get("DB_PORT"))
    DB_NAME = os.environ.get("DB_NAME")
    DB_ECHO = os.environ.get("DB_ECHO") == "true"

config = Config()