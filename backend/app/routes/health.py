from flask import Blueprint

health_bp = Blueprint('health_bp', __name__)

@health_bp.route("/health")
def health():
    return {"status" : "ok"}

