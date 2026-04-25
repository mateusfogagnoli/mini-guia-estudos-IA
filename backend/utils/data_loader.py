import json
from pathlib import Path

_DATA_FILE = Path(__file__).resolve().parent.parent / 'data' / 'sources.json'

_cache = None

def load_data():
    global _cache
    if _cache is None:
        with open(_DATA_FILE, 'r', encoding='utf-8') as f:
            _cache = json.load(f)
    return _cache
