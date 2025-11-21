from .start import router as start_router
from .players import router as players_router
from .matches import router as matches_router
from .default import router as default_router

__all__ = ['start_router', 'players_router', 'matches_router', 'default_router']

print("✅ Роутеры импортированы:")
print(f"   - start_router: {start_router}")
print(f"   - players_router: {players_router}") 
print(f"   - matches_router: {matches_router}")
print(f"   - default_router: {default_router}")
