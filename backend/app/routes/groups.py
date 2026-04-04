from flask import Blueprint, jsonify
from app.services.group_service import get_groups

groups_bp = Blueprint('groups_bp', __name__)

@groups_bp.route("/api/groups")
def groups():
    return jsonify({"groups" : get_groups()})


