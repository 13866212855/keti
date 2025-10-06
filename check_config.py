from app import app

print('DATABASE_URL:', app.config['SQLALCHEMY_DATABASE_URI'])