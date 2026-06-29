import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = "your-secret-key"

    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(
        BASE_DIR,
        "database.db"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Billing constants
    FIXED_CHARGE = 100
    ELECTRICITY_DUTY_PERCENT = 5
    GST_PERCENT = 18

    # Admin login
    ADMIN_USERNAME = "admin"
    ADMIN_PASSWORD = "admin123"