import os
import requests

from flask import Flask, render_template, request, redirect, session, jsonify
from dotenv import load_dotenv

from config import Config
from models import db, User, Announcement, Application


load_dotenv()


# =========================
# Setup
# =========================

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)


with app.app_context():
    db.create_all()



# =========================
# Links
# =========================

WEBSITE_NAME = "Epic Roleplays"

DISCORD_LINK = "https://discord.gg/YOUR_INVITE"

SERVER_LINK = "https://www.roblox.com/"



# =========================
# Home
# =========================

@app.route("/")
def home():

    announcements = Announcement.query.order_by(
        Announcement.created.desc()
    ).limit(5).all()


    staff = User.query.order_by(
        User.role.desc()
    ).all()


    return render_template(
        "index.html",
        website=WEBSITE_NAME,
        discord=DISCORD_LINK,
        server=SERVER_LINK,
        announcements=announcements,
        staff=staff
    )



# =========================
# Login
# =========================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")

        password = request.form.get("password")


        user = User.query.filter_by(
            username=username
        ).first()


        if user and user.check_password(password):

            session["admin"] = user.username

            session["user_id"] = user.id


            if user.must_change_password:

                return redirect("/change-password")


            return redirect("/dashboard")



        return render_template(
            "login.html",
            error="Invalid username or password"
        )


    return render_template(
        "login.html"
    )



@app.route("/logout")
def logout():

    session.pop("admin", None)

    session.pop("user_id", None)

    return redirect("/")



# =========================
# Change Password
# =========================

@app.route("/change-password", methods=["GET", "POST"])
def change_password():

    if "user_id" not in session:

        return redirect("/login")


    user = User.query.get(
        session["user_id"]
    )


    if request.method == "POST":

        password = request.form.get("password")


        user.set_password(password)

        user.must_change_password = False


        db.session.commit()


        return redirect("/dashboard")



    return render_template(
        "change_password.html"
    )



# =========================
# Dashboard
# =========================

@app.route("/dashboard")
def dashboard():

    if "admin" not in session:

        return redirect("/login")


    return render_template(
        "dashboard.html",
        admin=session["admin"]
    )

# =========================
# Applications
# =========================


@app.route("/apply")
def apply():

    return render_template(
        "apply.html"
    )



@app.route("/apply/<department>", methods=["GET", "POST"])
def department_apply(department):


    departments = {

        "law-enforcement":
        "Law Enforcement",

        "fire-department":
        "Fire Department",

        "ems":
        "Emergency Medical Services",

        "communications":
        "Communications"

    }


    if department not in departments:

        return redirect("/apply")



    if request.method == "POST":


        application = Application(

            applicant=request.form["applicant"],

            discord=request.form["discord"],

            department=departments[department],

            position=request.form["position"],

            experience=request.form["experience"],

            reason=request.form["reason"]

        )


        db.session.add(application)

        db.session.commit()



        return redirect(
            "/apply?submitted=true"
        )



    return render_template(

        "department_apply.html",

        department=departments[department]

    )

# =========================
# Announcements
# =========================

@app.route("/admin/announcements", methods=["GET", "POST"])
def announcements():

    if "admin" not in session:

        return redirect("/login")



    if request.method == "POST":

        title = request.form.get("title")

        content = request.form.get("content")


        if title and content:


            post = Announcement(

                title=title,

                content=content,

                author=session["admin"]

            )


            db.session.add(post)

            db.session.commit()



            webhook = os.getenv(
                "DISCORD_WEBHOOK"
            )


            if webhook:


                payload = {

                    "username": "Epic Roleplays",

                    "embeds": [

                        {

                            "title": title,

                            "description": content,

                            "color": 8120463,

                            "footer": {

                                "text":
                                f"Posted by {session['admin']}"

                            }

                        }

                    ]

                }



                try:

                    requests.post(
                        webhook,
                        json=payload,
                        timeout=5
                    )


                except Exception as e:

                    print(
                        "Webhook error:",
                        e
                    )



        return redirect(
            "/admin/announcements"
        )



    posts = Announcement.query.order_by(
        Announcement.created.desc()
    ).all()



    return render_template(
        "announcements.html",
        announcements=posts
    )




    # =========================
# Discord Staff Sync
# =========================

@app.route("/api/staff-sync", methods=["POST"])
def staff_sync():

    data = request.json

    staff_list = data.get(
        "staff",
        []
    )


    for staff in staff_list:


        user = User.query.filter_by(
            discord_id=staff["discord_id"]
        ).first()



        if user:


            user.username = staff["username"]

            user.avatar = staff["avatar"]

            user.role = staff["role"]

            user.online = staff["online"]



        else:


            user = User(

                discord_id=staff["discord_id"],

                username=staff["username"],

                avatar=staff["avatar"],

                role=staff["role"],

                online=staff["online"],

                must_change_password=True

            )


            user.set_password(
                "1234"
            )


            db.session.add(user)



    db.session.commit()



    return jsonify({

        "status": "success",

        "staff_updated": len(staff_list)

    })



# =========================
# Rules
# =========================

@app.route("/rules")
def rules():

    return render_template(
        "rules.html"
    )



# =========================
# Departments
# =========================

@app.route("/departments")
def departments():

    return render_template(
        "departments.html"
    )



# =========================
# Run
# =========================

if __name__ == "__main__":

    app.run(

        host="0.0.0.0",

        port=5000,

        debug=True

    )