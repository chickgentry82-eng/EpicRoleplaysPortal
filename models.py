from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash


db = SQLAlchemy()


class User(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    discord_id = db.Column(
        db.String(50),
        unique=True,
        nullable=False
    )

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    avatar = db.Column(
        db.String(255)
    )

    role = db.Column(
        db.String(100)
    )

    online = db.Column(
        db.Boolean,
        default=False
    )

    password = db.Column(
        db.String(255)
    )

    must_change_password = db.Column(
        db.Boolean,
        default=True
    )

    created = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )


    def set_password(self, password):

        self.password = generate_password_hash(
            password
        )


    def check_password(self, password):

        return check_password_hash(
            self.password,
            password
        )



class Announcement(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(200)
    )

    content = db.Column(
        db.Text
    )

    author = db.Column(
        db.String(100)
    )

    created = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )



class Application(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    applicant = db.Column(
        db.String(100)
    )

    discord = db.Column(
        db.String(100)
    )

    department = db.Column(
        db.String(100)
    )

    position = db.Column(
        db.String(100)
    )

    experience = db.Column(
        db.Text
    )

    reason = db.Column(
        db.Text
    )

    status = db.Column(
        db.String(50),
        default="Pending"
    )

    created = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )