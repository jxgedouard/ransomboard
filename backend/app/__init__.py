from app.routes.health import health_bp
from app.routes.groups import groups_bp
from app.routes.posts import posts_bp
from app.routes.stats import stats_bp
from flask import Flask 

def create_app() :
    # create and configure the app
    app = Flask(__name__)
    app.register_blueprint(health_bp)
    app.register_blueprint(groups_bp)
    app.register_blueprint(posts_bp)
    app.register_blueprint(stats_bp)
    return app