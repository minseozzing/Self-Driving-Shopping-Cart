# app/routes/rfid_route.py
from flask import Blueprint, jsonify

rfid_bp = Blueprint('rfid', __name__)

@rfid_bp.route('/scan', methods=['POST'])
def scan_rfid():
    return jsonify({"message": "rfid scan endpoint"})
