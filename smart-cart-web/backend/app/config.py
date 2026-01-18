import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Database
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'mysql+pymysql://root:password@localhost/SMART_CART')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # AWS S3
    AWS_ACCESS_KEY_ID = os.getenv('AWS_ACCESS_KEY_ID')
    AWS_SECRET_ACCESS_KEY = os.getenv('AWS_SECRET_ACCESS_KEY')
    AWS_REGION = os.getenv('AWS_REGION', 'ap-northeast-2')
    AWS_BUCKET_NAME = os.getenv('AWS_BUCKET_NAME')
    
    # Security
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
