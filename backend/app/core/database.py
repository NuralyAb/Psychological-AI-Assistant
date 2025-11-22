from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base
from sqlalchemy import String, TypeDecorator
from app.core.config import settings
import uuid

# Create async engine
database_url = settings.DATABASE_URL

# Handle different database types
connect_args = {}
is_sqlite = database_url.startswith("sqlite")

if database_url.startswith("postgresql://"):
    database_url = database_url.replace("postgresql://", "postgresql+asyncpg://", 1)
elif is_sqlite:
    # SQLite specific configuration - allow same thread for async
    connect_args = {"check_same_thread": False}

engine = create_async_engine(
    database_url,
    echo=settings.ENVIRONMENT == "development",
    future=True,
    connect_args=connect_args
)


# UUID type that works with both PostgreSQL and SQLite
class GUID(TypeDecorator):
    """Platform-independent GUID type.
    Uses PostgreSQL's UUID type when available, otherwise uses String(36).
    """
    impl = String
    cache_ok = True

    def load_dialect_impl(self, dialect):
        if dialect.name == 'postgresql':
            from sqlalchemy.dialects.postgresql import UUID
            return dialect.type_descriptor(UUID(as_uuid=True))
        else:
            return dialect.type_descriptor(String(36))

    def process_bind_param(self, value, dialect):
        if value is None:
            return value
        if dialect.name == 'postgresql':
            # For PostgreSQL, return UUID object or string
            if isinstance(value, uuid.UUID):
                return value
            return str(value) if value else None
        else:
            # For SQLite, always return string
            if isinstance(value, uuid.UUID):
                return str(value)
            return str(value) if value else None

    def process_result_value(self, value, dialect):
        if value is None:
            return value
        if dialect.name == 'postgresql':
            # For PostgreSQL, return UUID object
            if isinstance(value, uuid.UUID):
                return value
            return uuid.UUID(value) if value else None
        else:
            # For SQLite, convert string to UUID object for Python
            if isinstance(value, str) and value:
                try:
                    return uuid.UUID(value)
                except (ValueError, AttributeError, TypeError):
                    return value
            return value


# Use GUID for SQLite, UUID for PostgreSQL
def get_uuid_default():
    """Generate UUID default value"""
    return str(uuid.uuid4()) if is_sqlite else uuid.uuid4()

if is_sqlite:
    # For SQLite, use GUID which stores as String(36)
    ID_TYPE = GUID()
    ID_DEFAULT = get_uuid_default
else:
    # For PostgreSQL, use native UUID type
    from sqlalchemy.dialects.postgresql import UUID
    ID_TYPE = UUID(as_uuid=True)
    ID_DEFAULT = uuid.uuid4

# Create session factory
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False
)

# Base class for models
Base = declarative_base()


# Dependency for getting DB session
async def get_db() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()

