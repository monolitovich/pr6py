from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

class DatabaseEngine:
    def __init__(self, database_url = os.getenv('DATABASE_URL')):
        self.engine = create_engine(database_url, echo=True)
        self._session_factory = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)

    def get_engine(self):
        return self.engine

    def get_session(self):
        return self._session_factory()

