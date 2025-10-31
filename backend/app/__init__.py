from flask import Flask
from app.extensions import db, migrate, jwt, cors
from app.routes import users

def create_app():
    app = Flask(__name__)
    app.config.from_object('app.config.Config')
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    cors.init_app(app)
    
    # Register blueprints
    app.register_blueprint(users.bp)
    
    return app