from app.routes.health import health_bp
from flask import Flask 

def create_app() :
    # create and configure the app
    app = Flask(__name__)
    app.register_blueprint(health_bp)
    return app