from aiogram import BaseMiddleware
from aiogram.types import Message

from aiogram import BaseMiddleware
from aiogram.types import Message


class CounterMiddleware(BaseMiddleware):
    def init(self) -> None:
        self.counter = 0

    async def call(
        self,
        handler,
        event: Message,
        data
    ):
        self.counter += 1
        print(self.counter)
        data['counter'] = self.counter
        return await handler(event, data)