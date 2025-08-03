from flask import Blueprint, jsonify, request
from models import get_all_users, get_user_by_id, create_user

routes = Blueprint('routes', __name__)

@routes.route('/')
def health():
    return jsonify({"status": "API is working"}), 200

@routes.route('/users', methods=['GET'])
def users():
    return jsonify([dict(user) for user in get_all_users()])

@routes.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = get_user_by_id(user_id)
    if user:
        return jsonify(dict(user))
    return jsonify({"error": "User not found"}), 404

@routes.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()
    if not data or not data.get("name") or not data.get("email"):
        return jsonify({"error": "Invalid input"}), 400
    create_user(data['name'], data['email'])
    return jsonify({"message": "User created"}), 201
