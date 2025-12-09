from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy 
from config import Config

db = SQLAlchemy()
print(db)

def createApp():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    CORS(app);

    @app.route("/", methods = ["GET"])
    def home():
        return{"status": "ok", "message": "Backend is running"}

    return app

if __name__ == "__main__":
    app = createApp()
    app.run(debug=True)