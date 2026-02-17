class Config:
    SECRET_KEY = "your_secret_key"
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:Password123@localhost/expense_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False