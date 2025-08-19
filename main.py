from sqlalchemy.orm import Session
import os

from db import engine, SessionLocal, Base
from models import User, Post
import crud
from db import SessionLocal
from models import User, Post
from logger import get_logger

# Get logger
logger = get_logger()

# Create a database session
db = SessionLocal()


def init_db():
    """Initialize the database by creating all tables"""
    # Drop all tables if they exist
    Base.metadata.drop_all(bind=engine)
    # Create all tables
    Base.metadata.create_all(bind=engine)


def main():
    """Main function to demonstrate SQLAlchemy ORM CRUD operations"""
    # Use a context manager for the database session
    db = SessionLocal()
    try:
        logger.info("=== SQLAlchemy ORM CRUD Demo ===")

        # Create users
        logger.info("--- Creating Users ---")
        user1 = crud.create_user(db, username="john_doe", email="john@example.com")
        logger.info(f"Created user: {user1}")
        user2 = crud.create_user(db, username="jane_smith", email="jane@example.com")
        logger.info(f"Created user: {user2}")

        # Read users
        logger.info("--- Reading Users ---")
        all_users = crud.get_users(db)
        logger.info(f"All users: {all_users}")
        
        user_by_id = crud.get_user(db, user_id=1)
        logger.info(f"User with ID 1: {user_by_id}")
        
        user_by_username = crud.get_user_by_username(db, username="jane_smith")
        logger.info(f"User with username 'jane_smith': {user_by_username}")

        # Update user
        logger.info("--- Updating User ---")
        updated_user = crud.update_user(db, user_id=1, email="john.updated@example.com")
        logger.info(f"Updated user: {updated_user}")

        # Create posts
        logger.info("--- Creating Posts ---")
        post1 = crud.create_post(db, title="First Post", content="This is my first post!", user_id=1)
        logger.info(f"Created post: {post1}")
        post2 = crud.create_post(db, title="Hello World", content="Hello from SQLAlchemy!", user_id=1)
        logger.info(f"Created post: {post2}")
        post3 = crud.create_post(db, title="Jane's Post", content="This is Jane's first post!", user_id=2)
        logger.info(f"Created post: {post3}")

        # Read posts
        logger.info("--- Reading Posts ---")
        all_posts = crud.get_posts(db)
        logger.info(f"All posts: {all_posts}")
        
        user1_posts = crud.get_user_posts(db, user_id=1)
        logger.info(f"Posts by user with ID 1: {user1_posts}")

        # Update post
        logger.info("--- Updating Post ---")
        updated_post = crud.update_post(db, post_id=1, title="Updated First Post")
        logger.info(f"Updated post: {updated_post}")

        # Delete post
        logger.info("--- Deleting Post ---")
        deleted = crud.delete_post(db, post_id=3)
        logger.info(f"Post with ID 3 deleted: {deleted}")
        remaining_posts = crud.get_posts(db)
        logger.info(f"Remaining posts: {remaining_posts}")

        # Delete user
        logger.info("--- Deleting User ---")
        deleted = crud.delete_user(db, user_id=2)
        logger.info(f"User with ID 2 deleted: {deleted}")
        remaining_users = crud.get_users(db)
        logger.info(f"Remaining users: {remaining_users}")

    finally:
        db.close()


if __name__ == "__main__":
    # Initialize the database
    init_db()
    
    # Run the demo
    main()