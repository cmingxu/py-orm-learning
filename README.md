# SQLAlchemy ORM CRUD Demo with Flask API

This is a simple Python project demonstrating CRUD (Create, Read, Update, Delete) operations using SQLAlchemy ORM with SQLite database. It includes a Flask REST API to expose these operations via HTTP endpoints and a logging system for monitoring application activity.

## Project Structure

- `db.py` - Database connection setup
- `models.py` - SQLAlchemy ORM models
- `crud.py` - CRUD operations for models
- `main.py` - Demo script showcasing all operations
- `api.py` - Flask REST API exposing CRUD operations
- `logger.py` - Centralized logging configuration
- `requirements.txt` - Project dependencies

## Models

The project includes two models:

1. **User** - Represents a user with the following fields:
   - username - User's name (unique)
   - email - User's email address (unique)
   - id_card_no - User's ID card number (unique, optional)
   - hobbie - User's hobbies (optional)
   - dob - User's date of birth (optional)
   - ranking - User's numerical ranking (optional)
   - stars - User's star rating (optional float value)
   - created_at - Timestamp when the user was created

2. **Post** - Represents a blog post with title and content, associated with a user

## Setup and Running

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the demo script (CLI version):
   ```
   python main.py
   ```

3. Run the Flask API server:
   ```
   python api.py
   ```
   The API will be available at http://127.0.0.1:5000/

## CRUD Operations Demonstrated

### User Operations
- Create a new user
- Get a user by ID
- Get a user by username
- Get all users
- Update a user's information
- Delete a user

### Post Operations
- Create a new post
- Get a post by ID
- Get all posts
- Get all posts by a specific user
- Update a post's information
- Delete a post

## API Endpoints

### User Endpoints
- `GET /api/users` - Get all users
- `GET /api/users/{user_id}` - Get a specific user
- `POST /api/users` - Create a new user
- `DELETE /api/users/{user_id}` - Delete a user

### Post Endpoints
- `GET /api/posts` - Get all posts
- `GET /api/posts/{post_id}` - Get a specific post
- `POST /api/posts` - Create a new post
- `DELETE /api/posts/{post_id}` - Delete a post

### User Posts Endpoint
- `GET /api/users/{user_id}/posts` - Get all posts by a specific user

## Logging System

The application uses a centralized logging system that outputs to stdout by default. All application activities are logged with timestamps and appropriate log levels.

- **Configuration**: Logging is configured in `logger.py`
- **Usage**: All modules import and use the logger instance from `logger.py`
- **Log Format**: `timestamp - logger_name - log_level - message`
- **Default Level**: INFO

## API Usage Examples

### Create a User
```bash
curl -X POST -H "Content-Type: application/json" -d '{
  "username":"testuser",
  "email":"test@example.com",
  "id_card_no":"ID12345678",
  "hobbie":"Reading, Coding",
  "dob":"1990-01-15",
  "ranking":5,
  "stars":4.5
}' http://127.0.0.1:5000/api/users
```

Note: All fields except `username` and `email` are optional.

### Create a Post
```bash
curl -X POST -H "Content-Type: application/json" -d '{"title":"Test Post","content":"This is a test post","user_id":1}' http://127.0.0.1:5000/api/posts
```

### Get All Users
```bash
curl http://127.0.0.1:5000/api/users
```

### Get All Posts by a User
```bash
curl http://127.0.0.1:5000/api/users/1/posts
```

### Delete a Post
```bash
curl -X DELETE http://127.0.0.1:5000/api/posts/1
```