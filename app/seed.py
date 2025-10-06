import reflex as rx
import asyncio
import bcrypt
import os
from sqlalchemy import select
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.models import Base, Role, User


async def seed_database():
    """Seed the database with initial data (roles and super-admin user)."""
    db_url = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///reflex.db")
    if not db_url:
        print("DATABASE_URL not set. Skipping database seeding.")
        return
    print(f"Connecting to database at {db_url.split('@')[-1]}")
    engine = create_async_engine(db_url)
    async with engine.begin() as conn:
        print("Creating database tables...")
        await conn.run_sync(Base.metadata.create_all)
        print("Tables created successfully.")
    AsyncSessionLocal = sessionmaker(
        bind=engine, class_=AsyncSession, expire_on_commit=False
    )
    async with AsyncSessionLocal() as session:
        roles_to_create = {
            "super-admin": "Full access to all features.",
            "admin-sto": "Manages STO operations.",
            "leader": "Team leader for STO transactions.",
        }
        role_map = {}
        for role_name, description in roles_to_create.items():
            result = await session.execute(select(Role).where(Role.name == role_name))
            role = result.scalar_one_or_none()
            if not role:
                print(f"Creating role: {role_name}")
                role = Role(name=role_name, description=description)
                session.add(role)
                await session.commit()
                await session.refresh(role)
                print(f"Role '{role_name}' created.")
            else:
                print(f"Role '{role_name}' already exists.")
            role_map[role_name] = role
        super_admin_email = "superadmin@example.com"
        result = await session.execute(
            select(User).where(User.email == super_admin_email)
        )
        admin_user = result.scalar_one_or_none()
        if not admin_user:
            print(f"Creating super-admin user with email: {super_admin_email}")
            password = "password"
            hashed_password = bcrypt.hashpw(
                password.encode("utf-8"), bcrypt.gensalt()
            ).decode("utf-8")
            super_admin_role = role_map.get("super-admin")
            if super_admin_role:
                new_user = User(
                    username="superadmin",
                    email=super_admin_email,
                    full_name="Super Admin",
                    password_hash=hashed_password,
                    role_id=super_admin_role.id,
                )
                session.add(new_user)
                await session.commit()
                print("-" * 50)
                print("Super-admin user created successfully!")
                print(f"  Email: {super_admin_email}")
                print(f"  Password: {password}")
                print("-" * 50)
            else:
                print("Error: Could not find 'super-admin' role to create user.")
        else:
            print(f"Super-admin user with email '{super_admin_email}' already exists.")
    await engine.dispose()
    print("Seeding process finished.")


if __name__ == "__main__":
    asyncio.run(seed_database())