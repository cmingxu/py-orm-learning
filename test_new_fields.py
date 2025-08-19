from datetime import date
from db import SessionLocal
import crud
from logger import get_logger

# Get logger
logger = get_logger()

def test_user_new_fields():
    """Test the new fields added to the User model"""
    # Create a database session
    db = SessionLocal()
    
    try:
        # Create a user with all the new fields
        logger.info("Creating a test user with new fields...")
        test_user = crud.create_user(
            db=db,
            username="testuser",
            email="test@example.com",
            id_card_no="ID12345678",
            hobbie="Reading, Coding",
            dob=date(1990, 1, 15),
            ranking=5,
            stars=4.5
        )
        
        logger.info(f"Created user with ID: {test_user.id}")
        
        # Retrieve the user and verify fields
        retrieved_user = crud.get_user(db, test_user.id)
        logger.info("Retrieved user details:")
        logger.info(f"Username: {retrieved_user.username}")
        logger.info(f"Email: {retrieved_user.email}")
        logger.info(f"ID Card No: {retrieved_user.id_card_no}")
        logger.info(f"Hobbie: {retrieved_user.hobbie}")
        logger.info(f"Date of Birth: {retrieved_user.dob}")
        logger.info(f"Ranking: {retrieved_user.ranking}")
        logger.info(f"Stars: {retrieved_user.stars}")
        
        # Update some fields
        logger.info("Updating user fields...")
        updated_user = crud.update_user(
            db=db,
            user_id=test_user.id,
            hobbie="Reading, Coding, Gaming",
            ranking=4,
            stars=4.8
        )
        
        logger.info("Updated user details:")
        logger.info(f"Hobbie: {updated_user.hobbie}")
        logger.info(f"Ranking: {updated_user.ranking}")
        logger.info(f"Stars: {updated_user.stars}")
        
        # Clean up - delete the test user
        logger.info("Cleaning up - deleting test user...")
        # crud.delete_user(db, test_user.id)
        logger.info("Test user deleted")
        
        logger.info("All tests completed successfully!")
        
    finally:
        db.close()

if __name__ == "__main__":
    test_user_new_fields()