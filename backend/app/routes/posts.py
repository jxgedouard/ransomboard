from flask import Blueprint, request, jsonify
from app.services.post_service import get_posts, get_recent_posts

posts_bp = Blueprint('posts_bp', __name__)

@posts_bp.route("/api/posts")
def posts():
    group = request.args.get("group")
    limit = request.args.get("limit")

    res = get_posts(group, limit)
    return jsonify({"posts" : res})

@posts_bp.route("/api/posts/recent")
def recent_posts():
    res = get_recent_posts()
    return jsonify({"posts" : res})




