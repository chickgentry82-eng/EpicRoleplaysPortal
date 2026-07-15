from flask import Flask
from flask_bcrypt import Bcrypt

from config import Config
from models import db, User


app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)

bcrypt = Bcrypt(app)


with app.app_context():

    print("=== Epic Roleplays Admin Setup ===")

    username = input("Admin username: ")

    password = input("Admin password: ")


    existing = User.query.filter_by(
        username=username
    ).first()


    if existing:

        print("That username already exists.")

    else:

        hashed_password = bcrypt.generate_password_hash(
            password
        ).decode("utf-8")


        admin = User(
            username=username,
            password=hashed_password,
            role="Owner"
        )


        db.session.add(admin)

        db.session.commit()


        print("")
        print("✅ Admin account created!")
        print("You can now login at /login")