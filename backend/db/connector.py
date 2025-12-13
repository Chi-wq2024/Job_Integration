from sqlalchemy import NullPool, create_engine
from sqlalchemy.orm import declarative_base, scoped_session, sessionmaker

from backend.config import config

DECLARATIVE_BASE = declarative_base()

class Connector:
    def __init__(self,
                 username: str,
                 password: str,
                 host: str,
                 port: int,
                 db_name: str,
                 echo: bool=True):
        self.echo = echo
        self.engine_url = (
            f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{db_name}"
        )
        self.engine = self._create_engine(self.engine_url, self.echo)
        self.session_factory = scoped_session(sessionmaker(bind=self.engine))
        self.session = self.session_factory()
        self.base = DECLARATIVE_BASE

    def _create_engine(self, engine_url: str, echo: bool):
        engine = create_engine(engine_url, echo=echo, pool_pre_ping=True, poolclass=NullPool)
        return engine
    

db = Connector(
    username=config.DB_USERNAME,
    password=config.DB_PASSWORD,
    host=config.DB_HOST,
    port=config.DB_PORT,
    db_name=config.DB_NAME,
    echo=config.DB_ECHO,
)

from typing import Generator
# ... (上方是您原有的程式碼) ...

db = Connector(
    username=config.DB_USERNAME,
    password=config.DB_PASSWORD,
    host=config.DB_HOST,
    port=config.DB_PORT,
    db_name=config.DB_NAME,
    echo=config.DB_ECHO,
)

# 🚨 這是您需要新增的 FastAPI 資料庫依賴函數 🚨
def get_db() -> Generator:
    """
    FastAPI 依賴項：用於每次 API 請求時提供一個資料庫 Session，
    並在請求完成後釋放資源。
    """
    try:
        # 從 Connector 實例中獲取 scoped_session
        db_session = db.session_factory()
        yield db_session
    finally:
        # 使用 scoped_session 的 .remove() 方法來清理 Session 
        # (通常用於清理當前執行緒的 Session 資源)
        db.session_factory.remove()