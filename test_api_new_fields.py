import requests
import json
from datetime import date
from logger import get_logger

# Get logger
logger = get_logger()

# API base URL
BASE_URL = "http://127.0.0.1:5000/api"

def test_api_new_fields():
    """Test the API endpoints with the new User model fields"""
    
    # Create a test user with new fields
    logger.info("Creating a test user with new fields via API...")
    user_data = {
        "username": "apiuser",
        "email": "api@example.com",
        "id_card_no": "API98765432",
        "hobbie": "API Testing, Automation",
        "dob": "1995-05-20",
        "ranking": 3,
        "stars": 4.2
    }
    
    # POST request to create user
    response = requests.post(f"{BASE_URL}/users", json=user_data)
    
    if response.status_code == 201:
        user = response.json()
        user_id = user["id"]
        logger.info(f"Created user with ID: {user_id}")
        
        # Verify all fields were saved correctly
        logger.info("User data from API:")
        logger.info(f"Username: {user['username']}")
        logger.info(f"Email: {user['email']}")
        logger.info(f"ID Card No: {user['id_card_no']}")
        logger.info(f"Hobbie: {user['hobbie']}")
        logger.info(f"Date of Birth: {user['dob']}")
        logger.info(f"Ranking: {user['ranking']}")
        logger.info(f"Stars: {user['stars']}")
        
        # GET request to retrieve the user
        logger.info(f"Retrieving user with ID: {user_id}")
        get_response = requests.get(f"{BASE_URL}/users/{user_id}")
        
        if get_response.status_code == 200:
            retrieved_user = get_response.json()
            logger.info("Retrieved user data from API:")
            logger.info(f"Username: {retrieved_user['username']}")
            logger.info(f"Email: {retrieved_user['email']}")
            logger.info(f"ID Card No: {retrieved_user['id_card_no']}")
            logger.info(f"Hobbie: {retrieved_user['hobbie']}")
            logger.info(f"Date of Birth: {retrieved_user['dob']}")
            logger.info(f"Ranking: {retrieved_user['ranking']}")
            logger.info(f"Stars: {retrieved_user['stars']}")
            
            # Clean up - delete the test user
            logger.info(f"Cleaning up - deleting user with ID: {user_id}")
            delete_response = requests.delete(f"{BASE_URL}/users/{user_id}")
            
            if delete_response.status_code == 200:
                logger.info("Test user deleted successfully")
            else:
                logger.error(f"Failed to delete test user: {delete_response.status_code}")
        else:
            logger.error(f"Failed to retrieve user: {get_response.status_code}")
    else:
        logger.error(f"Failed to create user: {response.status_code}")
        logger.error(response.text)
    
    logger.info("API test completed!")

if __name__ == "__main__":
    test_api_new_fields()