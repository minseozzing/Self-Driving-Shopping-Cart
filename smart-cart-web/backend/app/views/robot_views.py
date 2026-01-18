from flask import Blueprint, jsonify

robot_bp = Blueprint('robot', __name__)

@robot_bp.route('/', methods=['GET'])
def index():
    return jsonify({"message": "Robot Blueprint"})
