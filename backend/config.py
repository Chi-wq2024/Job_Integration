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

# 組合完整的資料庫連線 URL 字串
# 注意：我們使用 'postgresql+psycopg2' 作為資料庫驅動
DATABASE_URL = (
    f"postgresql+psycopg2://"
    f"{config.DB_USERNAME}:"
    f"{config.DB_PASSWORD}@"
    f"{config.DB_HOST}:"
    f"{config.DB_PORT}/"
    f"{config.DB_NAME}"
)