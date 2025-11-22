"""
Script to initialize database - minimal setup
"""
import asyncio
from app.core.database import AsyncSessionLocal, engine, Base, ID_DEFAULT
from app.models.user import User
from app.models.conversation import Conversation, Message
from app.models.gamification import UserXP
from app.services.gamification_service import GamificationService


async def init_db():
    """Initialize database with minimal setup"""
    try:
        print("Creating database tables...")
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        print("Tables created successfully!")
    except Exception as e:
        print(f"Error creating tables: {e}")
        import traceback
        traceback.print_exc()
        return
    
    async with AsyncSessionLocal() as session:
        from sqlalchemy import select
        result = await session.execute(select(User).where(User.email == "default@bereke.kz"))
        default_user = result.scalar_one_or_none()
        
        if not default_user:
            default_user = User(
                id=ID_DEFAULT(),
                email="default@bereke.kz",
                password_hash="",
                full_name="Default User",
                department="Общий",
                position="Сотрудник",
                role="employee",
                is_active=True
            )
            session.add(default_user)
            await session.commit()
            await session.refresh(default_user)
            
            gamification_service = GamificationService()
            await gamification_service.get_or_create_user_xp(session, default_user.id)
            print("Default user created")
        else:
            print("Default user already exists")
    
    print("Database initialized successfully!")


if __name__ == "__main__":
    try:
        asyncio.run(init_db())
        print("Database initialized successfully!")
    except Exception as e:
        print(f"Error initializing database: {e}")
        import traceback
        traceback.print_exc()
