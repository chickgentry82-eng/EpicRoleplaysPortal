import os


class Config:

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "change-this"
    )

    SQLALCHEMY_DATABASE_URI = "sqlite:///epic.db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False