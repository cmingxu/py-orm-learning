from db import engine, Base
from models import User, Post
from logger import get_logger

# Get logger
logger = get_logger()

def recreate_database():
    """Drop all tables and recreate them with the updated schema"""
    logger.info("Dropping all tables...")
    Base.metadata.drop_all(bind=engine)
    
    logger.info("Creating all tables with updated schema...")
    Base.metadata.create_all(bind=engine)
    
    logger.info("Database tables recreated successfully!")

if __name__ == "__main__":
    recreate_database()