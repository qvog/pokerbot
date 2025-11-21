import sqlite3
from datetime import datetime
from typing import List, Tuple, Optional, Dict, Any

class PokerDatabase:
    def __init__(self, db_path: str = 'poker_stats.db'):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Инициализация базы данных"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS players (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL,
                    total_games INTEGER DEFAULT 0,
                    wins INTEGER DEFAULT 0,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS matches (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    match_id TEXT UNIQUE NOT NULL,
                    winner_id INTEGER NOT NULL,
                    match_date TEXT NOT NULL,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (winner_id) REFERENCES players (id)
                )
            ''')
            
            conn.commit()
    
    def add_player(self, name: str) -> bool:
        """Добавление нового игрока"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            try:
                cursor.execute('INSERT INTO players (name) VALUES (?)', (name,))
                conn.commit()
                return True
            except sqlite3.IntegrityError:
                return False
    
    def get_player(self, name: str) -> Optional[Tuple]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM players WHERE name = ?', (name,))
            return cursor.fetchone()
    
    def get_all_players(self) -> List[Tuple]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM players ORDER BY name')
            return cursor.fetchall()
    
    def generate_match_id(self) -> str:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT MAX(CAST(SUBSTR(match_id, 2) AS INTEGER)) FROM matches')
            result = cursor.fetchone()
            last_number = result[0] if result and result[0] is not None else 0
            return f"M{last_number + 1:03d}"
    
    def add_match(self, winner_name: str) -> Dict[str, Any]:
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # Получаем ID победителя
                cursor.execute('SELECT id FROM players WHERE name = ?', (winner_name,))
                winner = cursor.fetchone()
                
                if not winner:
                    return {'success': False, 'error': 'Player not found'}
                
                winner_id = winner[0]
                
                # Генерируем ID матча и дату
                match_id = self.generate_match_id()
                match_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                # Добавляем матч
                cursor.execute(
                    'INSERT INTO matches (match_id, winner_id, match_date) VALUES (?, ?, ?)',
                    (match_id, winner_id, match_date)
                )
                
                # Обновляем статистику победителя
                cursor.execute(
                    'UPDATE players SET total_games = total_games + 1, wins = wins + 1 WHERE id = ?',
                    (winner_id,)
                )
                
                # Обновляем статистику остальных игроков
                cursor.execute('UPDATE players SET total_games = total_games + 1 WHERE id != ?', (winner_id,))
                
                conn.commit()
                
                return {
                    'success': True, 
                    'match_id': match_id, 
                    'match_date': match_date,
                    'winner': winner_name
                }
                
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_player_stats(self, name: str) -> Optional[Dict[str, Any]]:
        player = self.get_player(name)
        if not player:
            return None
        
        player_id, name, total_games, wins, created_at = player
        win_rate = (wins / total_games * 100) if total_games > 0 else 0
        
        return {
            'name': name,
            'total_games': total_games,
            'wins': wins,
            'win_rate': round(win_rate, 2),
            'created_at': created_at
        }
    
    def get_all_matches(self) -> List[Tuple]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT m.match_id, p.name, m.match_date 
                FROM matches m 
                JOIN players p ON m.winner_id = p.id 
                ORDER BY m.created_at DESC
            ''')
            return cursor.fetchall()
    
    def get_recent_matches(self, limit: int = 10) -> List[Tuple]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT m.match_id, p.name, m.match_date 
                FROM matches m 
                JOIN players p ON m.winner_id = p.id 
                ORDER BY m.created_at DESC 
                LIMIT ?
            ''', (limit,))
            return cursor.fetchall()