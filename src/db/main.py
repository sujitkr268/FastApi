from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine
from sqlmodel import SQLModel

from src.config import Config

async_engine = create_async_engine(
    url=Config.DATABASE_URL,
    echo=True,
)


async def init_db() -> None:
    """Create database tables from registered SQLModel metadata."""
    async with async_engine.begin() as conn:
        from src.books.models import Book  # noqa: F401

        statement = text("select 'hello';")
        result = await conn.execute(statement)
        print(result.all())
        await conn.run_sync(SQLModel.metadata.create_all)
