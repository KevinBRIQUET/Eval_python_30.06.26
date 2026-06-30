import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# Configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///group_classes.db")

engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()


# Initialisation
def init_db() -> None:
    import models  # noqa: F401

    Base.metadata.create_all(bind=engine)
