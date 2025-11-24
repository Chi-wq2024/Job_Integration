from sqlalchemy import NullPool, create_engine
from sqlalchemy.orm import declarative_base, scoped_session, sessionmaker

from app.config import config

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