from flask import Flask
from flask_sqlalchemy import SQLAlchemy 
from flask_migrate import Migrate
import os
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

db = SQLAlchemy()
login_manager = LoginManager()
bcrypt = Bcrypt()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

def create_app():
    app = Flask(__name__, template_folder="templates", static_folder=os.path.join(BASE_DIR, '..', 'static'), static_url_path="/")
    app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///./database.db"
    app.config["SECRET_KEY"] = "f0b2c9e3d8a14a7e9f6c1b84d5a27e3f4b0c9d18a6e7f52c8d41e9a3b75f0c2e"


    from Project.Blueprints.short_ul.routes import link
    app.register_blueprint(link, url_prefix="/")

    from Project.Blueprints.user.models import User
    from Project.Blueprints.user.routes import user
    app.register_blueprint(user, url_prefix="/user")
    login_manager.init_app(app)
    @login_manager.user_loader
    def load_user(uid):
        return User.query.get(int(uid))

    db.init_app(app)
    bcrypt.init_app(app)
    Migrate(app, db)
    return app