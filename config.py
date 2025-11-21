import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
DATABASE_URL = 'poker_stats.db'

HELP_TEXT = """
🎮 ДАЛЬШЕ МЕНЬШЕ 😈🤙

КОМАНДЫ:
/start - Начать работу
/help - Показать команды
/add_player [имя] - Добавить игрока
/players - Список игроков
/stats [имя] - Статистика игрока
/add_match [победитель] - Добавить матч
/matches - Список матчей

ПРИМЕРЫ:
/add_player Родионозавр
/add_match Родионозавр
/stats Родионозавр
"""