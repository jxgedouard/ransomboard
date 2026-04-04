from flask import Flask
from flask_cors import CORS
from app.routes.health import health_bp
from app.routes.posts import posts_bp
from app.routes.groups import groups_bp
from app.routes.stats import stats_bp

def create_app():
    app = Flask(__name__)
    CORS(app)  # ← ajoute cette ligne
    app.register_blueprint(health_bp)
    app.register_blueprint(posts_bp)
    app.register_blueprint(groups_bp)
    app.register_blueprint(stats_bp)
    return app