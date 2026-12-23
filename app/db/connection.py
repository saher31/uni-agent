from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.config import settings

# SQLAlchemy converts Python to SQL, psycopg does the actual connection to Postgres
# (create_engine sees "+psycopg" in DATABASE_URL and imports psycopg by itself)
# the real connection happens on first use, not here
engine = create_engine(settings.database_url)

# a factory: each SessionLocal() gives a new session to read/write
SessionLocal = sessionmaker(engine)
