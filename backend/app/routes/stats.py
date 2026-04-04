from flask import Blueprint, request, jsonify
from app.services.stats_service import get_stats, get_timeline

stats_bp = Blueprint('stats_bp', __name__)

@stats_bp.route("/api/stats")
def stats():
    return jsonify({"stats" : get_stats()})

@stats_bp.route("/api/timeline")
def recent_posts():
    return jsonify({"timeline" : get_timeline()})




