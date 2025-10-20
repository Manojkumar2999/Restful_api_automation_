import json
import os

def load_config():
    """Reads config/config.json and returns it as a dictionary."""
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'config.json')
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)
