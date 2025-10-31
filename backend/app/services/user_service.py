from app.models.user import User
from app.extensions import db
from app.utils.validators import validate_email, validate_required_fields

class UserService:
    @staticmethod
    def create_user(data):
        """Create new user"""
        # Validate required fields
        required = ['username', 'password', 'email', 'nama']
        validate_required_fields(data, required)
        
        # Validate email format
        if not validate_email(data['email']):
            raise ValueError('Format email tidak valid')
        
        # Check if username exists
        if User.query.filter_by(username=data['username']).first():
            raise ValueError('Username sudah digunakan')
        
        # Check if email exists
        if User.query.filter_by(email=data['email']).first():
            raise ValueError('Email sudah digunakan')
        
        # Create user
        user = User(
            username=data['username'],
            email=data['email'],
            nama=data['nama']
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        return user
    
    @staticmethod
    def authenticate_user(username, password):
        """Authenticate user"""
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            return user
        return None
    
    @staticmethod
    def get_all_users():
        """Get all users without password"""
        users = User.query.all()
        return [user.to_dict() for user in users]
    
    @staticmethod
    def get_user_by_id(user_id):
        """Get user by ID"""
        return User.query.get(user_id)
    
    @staticmethod
    def update_user(user_id, data):
        """Update user"""
        user = User.query.get(user_id)
        if not user:
            raise ValueError('User tidak ditemukan')
        
        # Check username uniqueness if changed
        if 'username' in data and data['username'] != user.username:
            if User.query.filter_by(username=data['username']).first():
                raise ValueError('Username sudah digunakan')
            user.username = data['username']
        
        # Check email uniqueness if changed
        if 'email' in data and data['email'] != user.email:
            if not validate_email(data['email']):
                raise ValueError('Format email tidak valid')
            if User.query.filter_by(email=data['email']).first():
                raise ValueError('Email sudah digunakan')
            user.email = data['email']
        
        # Update nama
        if 'nama' in data:
            user.nama = data['nama']
        
        db.session.commit()
        return user
    
    @staticmethod
    def delete_user(user_id):
        """Delete user"""
        user = User.query.get(user_id)
        if not user:
            raise ValueError('User tidak ditemukan')
        
        db.session.delete(user)
        db.session.commit()
        return True