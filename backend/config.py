import os
import json
import dotenv

dotenv.load_dotenv()

class Config:
    def __init__(self, env: str):

        # 如果 env 不是正式環境
        if env != "production":
            # 1. 讀取 config.json 內容
            with open("config.json") as f:
                config_data: dict = json.load(f)
                print(config_data)
            
            # 2. 取得指定環境的設定
            env_config: dict = config_data.get(env, {})

            # 3. 將 JSON 內容設定成環境變數
            for key, value in env_config.items():
                os.environ[key] = str(value)

        # 4. 設定 config 實例的變數
        # Database
        self.DB_USERNAME = os.environ.get("DB_USER")
        self.DB_PASSWORD = os.environ.get("DB_PASSWORD")
        self.DB_HOST = os.environ.get("DB_HOST", 5432)
        self.DB_PORT = int(os.environ.get("DB_PORT"))
        self.DB_NAME = os.environ.get("DB_NAME")
        self.DB_ECHO = os.environ.get("DB_ECHO") == "true"

config = Config(os.getenv("FLASK_ENV", "local"))