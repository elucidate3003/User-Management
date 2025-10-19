import yaml
import os

def load_config():
    with open("config/config.yaml", 'r') as file:
        return yaml.safe_load(file)

BASE_URL = load_config()['base_url']
