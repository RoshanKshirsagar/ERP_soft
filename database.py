from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# Initialize extensions (but do not bind to app yet)
db = SQLAlchemy()
migrate = Migrate()

def init_db(app):
    """Bind database and migrations to the Flask app"""
    db.init_app(app)
    migrate.init_app(app, db)
