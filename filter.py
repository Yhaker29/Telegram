from aiogram.filters import Filter
from aiogram.types import Message
from Databaze.engine import session_maker
from Databaze.queries import user_role

class Filter_role(Filter):
    def __init__(self, role: str) -> None:
        self.role = role

    async def __call__(self, message: Message) -> bool:
        async with session_maker() as sesion:
                user_role1=await user_role(sesion,message.from_user.id)
                return user_role1==self.role