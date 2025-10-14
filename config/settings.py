import yaml
import os

def get_env():
    return os.getenv("ENV", "test")  # default to test

def load_config():
    env = get_env()
    with open(f"config/{env}_env.yaml", "r") as file:
        return yaml.safe_load(file)

CONFIG = load_config()

def get_base_url():
    return CONFIG['base_url']
