from flask import render_template, Blueprint, request
from flask_login import login_manager, login_user, logout_user, login_required, current_user
from Project.Blueprints.user.models import User
from Project import db, bcrypt

user = Blueprint("user", __name__, template_folder="templates")

@user.route("/login", methods=["POST", "GET"])
def login():
    error = ""

    if not current_user.is_authenticated:
        if request.method == "GET":
            return render_template("login.html")
        else:
            #get User object by username
            username = request.form["username"].strip()
            user = User.query.filter_by(username=username).first()
            if user:
                if bcrypt.check_password_hash(user.password, request.form["password"]):
                    login_user(user, remember=True)
                    error = "Successfully Logged in"
                else:
                    error =  "Incorrect Password"
            else:
                error =  "Username does not exist"
    else:
        error =  "You are already logged in"
    return render_template("login.html", error=error)
    
@user.route("/logout")
def logout():
    if current_user.is_authenticated:
        logout_user()
        return "Successfully logged out"
    else:
        return "You need to be logged in to log out"
    
@user.route("/signup", methods=["POST", "GET"])
def signup():
    error = ""
    if request.method == "GET":
        #render the form
        return render_template("signup.html")
    else:
        # create account
        username = request.form["username"]
        password = request.form["password"]
        hashed_password = bcrypt.generate_password_hash(password)
        user = User.query.filter_by(username=username).first()
        if not user:
            user = User(username=username, password=hashed_password)
            db.session.add(user)
            db.session.commit()
            login_user(user, remember=True)
            error = "Successfully created user"
        else:
            error = "User already exists!"
    return render_template("signup.html", error=error)