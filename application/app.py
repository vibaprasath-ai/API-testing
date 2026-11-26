from flask import Flask
from flasgger import Swagger
from modules import db
from routes import register

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///employees.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
swagger = Swagger(app)

register(app)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)