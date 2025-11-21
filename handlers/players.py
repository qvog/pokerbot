from aiogram import Router, types
from aiogram.filters import Command
from database import PokerDatabase

router = Router()
db = PokerDatabase()

@router.message(Command("add_player"))
async def cmd_add_player(message: types.Message):
    if not message.text or len(message.text.split()) < 2:
        await message.answer("❌ Укажите имя игрока: /add_player [имя]")
        return
    
    player_name = ' '.join(message.text.split()[1:])
    
    if db.add_player(player_name):
        await message.answer(f"✅ Игрок '{player_name}' успешно добавлен!")
    else:
        await message.answer(f"❌ Игрок '{player_name}' уже существует!")

@router.message(Command("players"))
async def cmd_players(message: types.Message):
    players = db.get_all_players()
    
    if not players:
        await message.answer("📝 Список игроков пуст")
        return
    
    players_list = "👥 Список лапочек:\n\n"
    for player in players:
        player_id, name, total_games, wins, created_at = player
        win_rate = (wins / total_games * 100) if total_games > 0 else 0
        players_list += f"• {name} - Игр: {total_games}, Побед: {wins} ({win_rate:.1f}%)\n"
    
    await message.answer(players_list)

@router.message(Command("stats"))
async def cmd_stats(message: types.Message):
    if not message.text or len(message.text.split()) < 2:
        await message.answer("❌ Укажите имя игрока: /stats [имя]")
        return
    
    player_name = ' '.join(message.text.split()[1:])
    stats = db.get_player_stats(player_name)
    
    if not stats:
        await message.answer(f"❌ Игрок '{player_name}' не найден!")
        return
    
    response = (
        f"📊 Статистика кайфариков {stats['name']}:\n\n"
        f"🎮 Всего игр: {stats['total_games']}\n"
        f"🏆 Побед: {stats['wins']}\n"
        f"📈 Винрейт: {stats['win_rate']}%\n"
        f"📅 Зарегистрирован: {stats['created_at'][:10]}"
    )
    
    await message.answer(response)
