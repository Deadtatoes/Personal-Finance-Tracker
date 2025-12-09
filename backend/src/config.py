from dotenv import load_dotenv
import os

var = load_dotenv()

class Config: 
    dbUser = os.getenv('DB_USERNAME')
    dbPassword = os.getenv('DB_PASSWORD')
    dbHost = os.getenv('DB_HOST')
    dbName = os.getenv('DB')

    SQLALCHEMY_DATABASE_URI= (
        f"mysql+mysqlconnector://{dbUser}:{dbPassword}@{dbHost}/{dbName}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

print("DB URI", Config.SQLALCHEMY_DATABASE_URI)