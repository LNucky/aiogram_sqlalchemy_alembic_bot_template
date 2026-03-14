from aiogram.types import Message
from aiogram import Router
from aiogram.filters import Command
from sqlalchemy.ext.asyncio import AsyncSession

from db.repositories import UserRepository

router = Router()


@router.message(Command("start"))
async def start_handler(message: Message, session: AsyncSession):
    user_repo = UserRepository(session)
    await user_repo.get_or_create_by_telegram_id(message.from_user.id)
    await message.answer(text="Привет! Я шаблон бота с aiogram и SQLAlchemy.")
