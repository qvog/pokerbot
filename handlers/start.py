from aiogram import Router, types
from aiogram.filters import Command
from config import HELP_TEXT

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Добро пожаловать в Дальше меньше! 😈🤙 \n\n"
        "Используйте /help для просмотра всех команд"
    )

@router.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer(HELP_TEXT)