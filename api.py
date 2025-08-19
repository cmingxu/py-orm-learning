from flask import Flask, request, jsonify
from flask_restful import Api, Resource
from sqlalchemy.orm import Session
from datetime import datetime, date

from db import engine, SessionLocal, Base
from models import User, Post
import crud
from logger import get_logger

# Get logger
logger = get_logger()

# Initialize Flask app
app = Flask(__name__)
api = Api(app)

# Dependency to get the database session
def get_db():
    db = SessionLocal()
    try:
        return db
    finally:
        db.close()

# User API Resources
class UserResource(Resource):
    def get(self, user_id=None):
        """Get a specific user by ID or all users"""
        if user_id:
            logger.info(f"GET request for user with ID: {user_id}")
        else:
            logger.info("GET request for all users")
        db = get_db()
        if user_id:
            # Show - Get a specific user
            user = crud.get_user(db, user_id)
            if user:
                return {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "id_card_no": user.id_card_no,
                    "hobbie": user.hobbie,
                    "dob": user.dob.isoformat() if user.dob else None,
                    "ranking": user.ranking,
                    "stars": user.stars,
                    "created_at": user.created_at.isoformat() if user.created_at else None
                }
            return {"error": "User not found"}, 404
        else:
            # Index - Get all users with pagination
            page = request.args.get('page', 1, type=int)
            limit = request.args.get('limit', 10, type=int)
            skip = (page - 1) * limit
            
            users = crud.get_users(db, skip=skip, limit=limit)
            total_users = db.query(User).count()
            total_pages = (total_users + limit - 1) // limit
            
            return {
                "users": [{
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "id_card_no": user.id_card_no,
                    "hobbie": user.hobbie,
                    "dob": user.dob.isoformat() if user.dob else None,
                    "ranking": user.ranking,
                    "stars": user.stars,
                    "created_at": user.created_at.isoformat() if user.created_at else None
                } for user in users],
                "pagination": {
                    "page": page,
                    "limit": limit,
                    "total": total_users,
                    "total_pages": total_pages,
                    "has_next": page < total_pages,
                    "has_prev": page > 1
                }
            }
    
    def post(self):
        """Create a new user"""
        logger.info("POST request to create a new user")
        db = get_db()
        data = request.get_json()
        logger.info(f"User data: {data}")
        
        if not data or not all(k in data for k in ("username", "email")):
            return {"error": "Username and email are required"}, 400
        
        # Check if username already exists
        existing_user = crud.get_user_by_username(db, data["username"])
        if existing_user:
            return {"error": "Username already exists"}, 400
        
        # Create user
        # Convert dob string to date object if provided
        dob_value = None
        if data.get("dob"):
            try:
                dob_value = date.fromisoformat(data.get("dob"))
            except ValueError:
                return {"error": "Invalid date format for dob. Use YYYY-MM-DD format."}, 400
                
        user = crud.create_user(
            db, 
            username=data["username"], 
            email=data["email"],
            id_card_no=data.get("id_card_no"),
            hobbie=data.get("hobbie"),
            dob=dob_value,
            ranking=data.get("ranking"),
            stars=data.get("stars")
        )
        
        return {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "id_card_no": user.id_card_no,
            "hobbie": user.hobbie,
            "dob": user.dob.isoformat() if user.dob else None,
            "ranking": user.ranking,
            "stars": user.stars,
            "created_at": user.created_at.isoformat() if user.created_at else None
        }, 201
    
    def delete(self, user_id):
        """Delete a user"""
        logger.info(f"DELETE request for user with ID: {user_id}")
        db = get_db()
        success = crud.delete_user(db, user_id)
        
        if success:
            return {"message": f"User {user_id} deleted successfully"}
        return {"error": "User not found"}, 404

# Post API Resources
class PostResource(Resource):
    def get(self, post_id=None):
        """Get a specific post by ID or all posts"""
        if post_id:
            logger.info(f"GET request for post with ID: {post_id}")
        else:
            logger.info("GET request for all posts")
        db = get_db()
        if post_id:
            # Show - Get a specific post
            post = crud.get_post(db, post_id)
            if post:
                return {
                    "id": post.id,
                    "title": post.title,
                    "content": post.content,
                    "user_id": post.user_id,
                    "created_at": post.created_at.isoformat() if post.created_at else None
                }
            return {"error": "Post not found"}, 404
        else:
            # Index - Get all posts
            posts = crud.get_posts(db)
            return [{
                "id": post.id,
                "title": post.title,
                "content": post.content,
                "user_id": post.user_id,
                "created_at": post.created_at.isoformat() if post.created_at else None
            } for post in posts]
    
    def post(self):
        """Create a new post"""
        logger.info("POST request to create a new post")
        db = get_db()
        data = request.get_json()
        logger.info(f"Post data: {data}")
        
        if not data or not all(k in data for k in ("title", "content", "user_id")):
            return {"error": "Title, content, and user_id are required"}, 400
        
        # Check if user exists
        user = crud.get_user(db, data["user_id"])
        if not user:
            return {"error": "User not found"}, 404
        
        # Create post
        post = crud.create_post(
            db, 
            title=data["title"], 
            content=data["content"], 
            user_id=data["user_id"]
        )
        
        return {
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "user_id": post.user_id,
            "created_at": post.created_at.isoformat() if post.created_at else None
        }, 201
    
    def delete(self, post_id):
        """Delete a post"""
        logger.info(f"DELETE request for post with ID: {post_id}")
        db = get_db()
        success = crud.delete_post(db, post_id)
        
        if success:
            return {"message": f"Post {post_id} deleted successfully"}
        return {"error": "Post not found"}, 404

# User Posts API Resource
class UserPostsResource(Resource):
    def get(self, user_id):
        """Get all posts by a specific user"""
        logger.info(f"GET request for posts by user with ID: {user_id}")
        db = get_db()
        
        # Check if user exists
        user = crud.get_user(db, user_id)
        if not user:
            return {"error": "User not found"}, 404
        
        # Get user's posts
        posts = crud.get_user_posts(db, user_id)
        return [{
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "user_id": post.user_id,
            "created_at": post.created_at.isoformat() if post.created_at else None
        } for post in posts]

# API Routes
api.add_resource(UserResource, '/api/users', '/api/users/<int:user_id>')
api.add_resource(PostResource, '/api/posts', '/api/posts/<int:post_id>')
api.add_resource(UserPostsResource, '/api/users/<int:user_id>/posts')

# Root route
@app.route('/')
def index():
    return jsonify({"message": "Welcome to the SQLAlchemy ORM API"})

if __name__ == '__main__':
    # Create tables if they don't exist
    logger.info("Creating database tables if they don't exist")
    Base.metadata.create_all(bind=engine)
    
    # Run the Flask app
    logger.info("Starting Flask API server on http://127.0.0.1:5001")
    app.run(debug=True, port=5001)