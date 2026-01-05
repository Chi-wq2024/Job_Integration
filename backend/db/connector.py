

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, scoped_session, sessionmaker
from sqlalchemy.pool import NullPool

from config import config

DECLARATIVE_BASE = declarative_base()

class Connector:
    def __init__(
        self,
        username: str,
        password: str,
        host: str,
        port: int,
        db_name: str,
        echo: bool = True,
    ):
        self.engine_url = (
            f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{db_name}"
        )
        self.engine = create_engine(
            self.engine_url,
            echo=echo,
            pool_pre_ping=True,
            poolclass=NullPool,
        )

        self.session = scoped_session(sessionmaker(bind=self.engine))
        self.base = DECLARATIVE_BASE

db = Connector(
    username=config.DB_USERNAME,
    password=config.DB_PASSWORD,
    host=config.DB_HOST,
    port=config.DB_PORT,
    db_name=config.DB_NAME,
    echo=config.DB_ECHO,
)
