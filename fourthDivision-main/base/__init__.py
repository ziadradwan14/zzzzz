
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_mail import Mail
from itsdangerous import URLSafeTimedSerializer


app = Flask(__name__)

app.config['SECRET_KEY'] = '587eda01a4babc9ddea28e8972fed72b6f45e139771126521b6dfa7585da99a57d5610ed8163570998ccdccf6492b69dffd492716b1898f53cee6c0a1d65c960'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False
app.config['MAIL_USERNAME'] = 'ae9879026@gmail.com'
app.config['MAIL_PASSWORD'] = 'jlzmkhuwvymaatcu'

mail = Mail(app)

db = SQLAlchemy(app)
scrypt = Bcrypt(app)

serializer = URLSafeTimedSerializer(app.config['SECRET_KEY'])

loginManager = LoginManager(app)
loginManager.login_view = 'user.login'

from base.userLogin.routes import user
from base.main.route import main

app.register_blueprint(user)
app.register_blueprint(main)
