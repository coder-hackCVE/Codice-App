from pathlib import Path
from datetime import timedelta

SECRET_KEY = "FATIMA_MATIAS_MORALES"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATABASE_URL = f"sqlite:///{BASE_DIR}/codice.db"
