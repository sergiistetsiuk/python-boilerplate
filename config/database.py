from sqlalchemy import MetaData,create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from config.app import settings

convention = {
    "ix": "%(table_name)s_%(column_0_N_name)s_index",
    "uq": "%(table_name)s_%(column_0_N_name)s_unique",
    "ck": "%(table_name)s_%(constraint_name)s_check",
    "fk": "%(table_name)s_%(column_0_N_name)s_foreign",
    "pk": "%(table_name)s_pkey",
}

metadata = MetaData(
    schema=settings.DB_SCHEMA,
    naming_convention=convention,
)

class Base(DeclarativeBase):
    metadata = metadata

DATABASE_URL = (
    f"postgresql+psycopg://{settings.DB_USERNAME}:{settings.DB_PASSWORD}"
    f"@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_DATABASE}"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,     # checks connection before use
    pool_recycle=1800,      # restarts connections (important for AWS)
    pool_size=5,            # pool_size ≈ (CPU cores × 2) + 1
    max_overflow=10,
    pool_timeout=30,        # how long to wait for connection
    connect_args={
        "options": f"-csearch_path={settings.DB_SCHEMA}" # sets the search path to the specified schema,
    }
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)