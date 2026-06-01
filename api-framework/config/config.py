# ================================================================
# FILE: config/config.py
# PURPOSE: .env file padichi settings provide pannum
# ================================================================

import os
from dotenv import load_dotenv

# .env file memory-la load pannu
load_dotenv()


class Config:
    # API base URL
    BASE_URL = os.getenv("BASE_URL", "https://restful-booker.herokuapp.com")

    # Admin login credentials
    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "password123")
