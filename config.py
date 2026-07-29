import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

APP_NAME = "AI Smart Irrigation System"

SECRET_KEY = "smart_irrigation_ai"

MODEL_PATH = os.path.join(BASE_DIR, "models", "irrigation_model.pkl")

DATABASE_PATH = os.path.join(BASE_DIR, "database", "irrigation.db")

DATASET_PATH = os.path.join(BASE_DIR, "dataset", "irrigation.csv")

os.makedirs(os.path.join(BASE_DIR, "models"), exist_ok=True)
os.makedirs(os.path.join(BASE_DIR, "database"), exist_ok=True)
os.makedirs(os.path.join(BASE_DIR, "dataset"), exist_ok=True)