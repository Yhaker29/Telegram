from sqlalchemy import select, update, or_
from Databaze.models import user, sticers


async def add_user(session,telegram_id,user_name,telegram_name):
      new_user=user(telegram_id=telegram_id,telegram_name=telegram_name,user_name=user_name,role="host")
      session.add(new_user)
      await session.commit()

async def get_user(session,telegram_id):
    user1=select(user).where(user.telegram_id == telegram_id)
    result=await session.execute(user1)
    return result.scalar_one_or_none()

async def get_users(session):
    user1=select(user)
    result=await session.execute(user1)
    return result.scalars().all()

async def get_users_for_admin(session):
    user1=select(user).where(
        or_(user.role.not_in(['admin','owener']),
            user.role.is_(None)))
    result=await session.execute(user1)
    return result.scalars().all()

async def get_user_by_telegram_name(session,name):
    user1=select(user).where(user.telegram_name == name)
    result = await session.execute(user1)
    return result.scalar_one_or_none()

async def add_admin(session,telegram_id):
    user1=select(user).where(user.telegram_id == telegram_id)
    result = await session.execute(user1)
    return result.scalar_one_or_none()

async def add_sticer(session, sticer_id):
    new_user = sticers( sticker_id= sticer_id)
    session.add(new_user)
    await session.commit()

async def update_user_role(session,telegram_id,role):
    role_request=update(user).where(user.telegram_id == telegram_id).values(role=role)
    result=await session.execute(role_request)
    await session.commit()

async def user_role(session,telegram_id):
    role = select(user.role).where(user.telegram_id == telegram_id)
    result = await session.execute(role)
    return result.scalar_one_or_none()

async def get_admins(session):
    user1=select(user).where(user.role=="admin")
    result=await session.execute(user1)
    return result.scalars().all()