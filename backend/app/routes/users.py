from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from app.services.user_service import UserService

bp = Blueprint('users', __name__, url_prefix='/users')

@bp.route('/register', methods=['POST'])
def register():
    """Register new user"""
    try:
        data = request.get_json()
        user = UserService.create_user(data)
        return jsonify({'message': 'Registrasi berhasil'}), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'Terjadi kesalahan server'}), 500

@bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'error': 'Username dan password wajib diisi'}), 400
        
        user = UserService.authenticate_user(username, password)
        if user:
            token = create_access_token(identity=user.id)
            return jsonify({
                'message': 'Login berhasil',
                'token': token,
                'user': user.to_dict()
            }), 200
        else:
            return jsonify({'error': 'Username atau password salah'}), 401
    except Exception as e:
        return jsonify({'error': 'Terjadi kesalahan server'}), 500

@bp.route('', methods=['GET'])
def get_users():
    """Get all users - NO JWT REQUIRED"""
    try:
        users = UserService.get_all_users()
        return jsonify(users), 200
    except Exception as e:
        print(f"Error in get_users: {e}")  # Debug print
        return jsonify({'error': 'Terjadi kesalahan server'}), 500

@bp.route('/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """Update user - NO JWT REQUIRED"""
    try:
        data = request.get_json()
        user = UserService.update_user(user_id, data)
        return jsonify({'message': 'Data user berhasil diperbarui'}), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        print(f"Error in update_user: {e}")  # Debug print
        return jsonify({'error': 'Terjadi kesalahan server'}), 500

@bp.route('/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Delete user - NO JWT REQUIRED"""
    try:
        UserService.delete_user(user_id)
        return jsonify({'message': 'User berhasil dihapus'}), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        print(f"Error in delete_user: {e}")  # Debug print
        return jsonify({'error': 'Terjadi kesalahan server'}), 500