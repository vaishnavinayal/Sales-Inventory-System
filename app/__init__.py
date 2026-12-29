from flask import Flask
from flask_login import LoginManager
import os

# Get the base directory of the project
basedir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))

app = Flask(__name__, 
           template_folder=os.path.join(basedir, 'frontend'),
           static_folder=os.path.join(basedir, 'frontend'))
app.secret_key = 'sales-inventory-secret-key-2024'

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

from app import routes

@login_manager.user_loader
def load_user(user_id):
    from app.models import User
    return User.get(user_id)