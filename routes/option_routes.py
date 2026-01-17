from flask import Blueprint, jsonify
from services.option_service import get_option_data

option_bp = Blueprint("option", __name__)

@option_bp.route("/option", methods=["GET"])
def option():
    return jsonify(get_option_data())
