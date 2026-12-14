from contextlib import contextmanager
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, scoped_session, sessionmaker

from helpers.environment import environment

DB_NAME = environment.get("DB_NAME", "censoescolar")
DB_HOST = environment.get("DB_HOST", "localhost")
DB_PORT = environment.get("DB_PORT", "5435")
DB_USER = environment.get("DB_USER", "postgres")
DB_PASSWORD = environment.get("DB_PASSWORD", "123456")

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True, future=True)
SessionLocal = scoped_session(
    sessionmaker(autocommit=False, autoflush=False, bind=engine)
)

Base = declarative_base()


def get_session():
    return SessionLocal()


@contextmanager
def session_scope():
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
