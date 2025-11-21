from aiogram import Router, types
from aiogram.filters import Command
from database import PokerDatabase

router = Router()
db = PokerDatabase()

@router.message(Command("add_match"))
async def add_match_handler(message: types.Message):
    print("🎯 ХЕНДЛЕР add_match ВЫЗВАН!")
    
    # Получаем аргументы команды
    args = message.text.split()[1:]  # убираем саму команду
    
    if not args:
        await message.answer("❌ Укажите имя победителя: /add_match [имя]")
        return
    
    winner_name = ' '.join(args)
    print(f"🔍 Обрабатываем победителя: {winner_name}")
    
    # Добавляем матч
    result = db.add_match(winner_name)
    print(f"📊 Результат БД: {result}")
    
    if result['success']:
        # Получаем обновленную статистику
        stats = db.get_player_stats(winner_name)
        response = (
            f"✅ Матч успешно добавлен!\n\n"
            f"🎮 ID матча: {result['match_id']}\n"
            f"🏆 Победитель: {result['winner']}\n"
            f"📅 Дата: {result['match_date'][:16]}\n\n"
            f"📊 Обновленная статистика {winner_name}:\n"
            f"Игр: {stats['total_games']} | "
            f"Побед: {stats['wins']} | "
            f"Винрейт: {stats['win_rate']}%"
        )
        await message.answer(response)
        print("✅ Ответ отправлен в Telegram")
    else:
        error_msg = result['error']
        if error_msg == 'Player not found':
            await message.answer(f"❌ Игрок '{winner_name}' не найден!")
        else:
            await message.answer(f"❌ Ошибка: {error_msg}")
        print(f"❌ Ошибка: {error_msg}")

@router.message(Command("matches"))
async def matches_handler(message: types.Message):
    print("🎯 ХЕНДЛЕР matches ВЫЗВАН!")
    matches = db.get_all_matches()
    
    if not matches:
        await message.answer("📊 Матчей еще не было")
        return
    
    matches_list = "📊 История матчей:\n\n"
    for match in matches[:10]:
        match_id, winner, date = match
        matches_list += f"{match_id} - 🏆 {winner} - {date[:10]}\n"
    
    await message.answer(matches_list)

@router.message(Command("recent_matches"))
async def recent_matches_handler(message: types.Message):
    print("🎯 ХЕНДЛЕР recent_matches ВЫЗВАН!")
    await message.answer("✅ Команда recent_matches работает!")