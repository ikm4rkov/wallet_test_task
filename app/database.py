import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://postgres:postgres@db:5432/wallets_db"
)

# Async engine and sessionmaker
engine = create_async_engine(
    DATABASE_URL,
    echo=False,
    future=True
)

AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def get_session() -> AsyncSession:
    """Dependency to get an async DB session."""
    async with AsyncSessionLocal() as session:
        yield session


async def init_db():
    """
    Optional helper. Migrations should be used in production.
    """
    async with engine.begin() as conn:
        await conn.run_sync(lambda sync_conn: None)
