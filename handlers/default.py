from aiogram import Router, types
from database import PokerDatabase

router = Router()
db = PokerDatabase()

@router.message()
async def default_handler(message: types.Message):
    text = message.text.strip()
    
    # Игнорируем команды
    if text.startswith('/'):
        print(f"⚠️  Неизвестная команда: '{text}'")
        return
    
    # Обрабатываем имена игроков
    stats = db.get_player_stats(text)
    if stats:
        response = (
            f"📊 {stats['name']}:\n"
            f"🎮 Игр: {stats['total_games']} | "
            f"🏆 Побед: {stats['wins']} | "
            f"📈 Винрейт: {stats['win_rate']}%"
        )
        await message.answer(response)
    else:
        await message.answer(
            f"❌ Игрок '{text}' не найден.\nДобавьте его: /add_player {text}"
        )