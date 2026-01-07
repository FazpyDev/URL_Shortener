from flask import render_template, Blueprint, request, redirect
from Project.Blueprints.short_ul.models import Link
from Project import db
import random
import string
# Define allowed characters
letters = string.ascii_letters          # a-zA-Z
digits = string.digits                  # 0-9
specials = "!@#$%^&*()-_=+[]{}|;:',<>?~`"  # Exclude / and .

all_chars = letters + digits + specials
link = Blueprint("link", __name__, template_folder="templates")

@link.route("/", methods=["GET", "POST"])
def generator():
    errors = {}
    linkStr = ""

    if request.method == "GET":
        return render_template("generator.html")
    else:
        ogLink = request.form["oglink"]
        link = Link.query.filter_by(ogLink=ogLink).first()
        if not link:
            random_string = ''.join(random.choice(all_chars) for _ in range(6))
            link = Link.query.filter_by(newLink=random_string).first()
            if not link:
                link = Link(ogLink = ogLink, newLink=random_string)
                db.session.add(link)
                db.session.commit()
                linkStr = f"http://127.0.0.1:5000/{random_string}"
            else:

                return "Failure"
        else:
            linkStr = f"http://127.0.0.1:5000/{link.newLink}"
            db.session.add(link)
            db.session.commit()
    
    return render_template(
        "generator.html",
        url=linkStr,

        )

@link.route("/<x>")
def red(x):
    link = Link.query.filter_by(newLink=x).first()
    if link:
        return redirect(link.ogLink)
    else:
        return redirect("/")
    
