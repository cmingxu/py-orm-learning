from sqlalchemy.orm import Session
from typing import List, Optional

from models import User, Post


# User CRUD operations
def create_user(db: Session, username: str, email: str, id_card_no: str = None, 
               hobbie: str = None, dob: str = None, ranking: int = None, 
               stars: float = None) -> User:
    """Create a new user"""
    db_user = User(
        username=username, 
        email=email,
        id_card_no=id_card_no,
        hobbie=hobbie,
        dob=dob,
        ranking=ranking,
        stars=stars
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_user(db: Session, user_id: int) -> Optional[User]:
    """Get a user by ID"""
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_username(db: Session, username: str) -> Optional[User]:
    """Get a user by username"""
    return db.query(User).filter(User.username == username).first()


def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
    """Get all users with pagination"""
    return db.query(User).offset(skip).limit(limit).all()


def update_user(db: Session, user_id: int, username: Optional[str] = None, 
               email: Optional[str] = None, id_card_no: Optional[str] = None,
               hobbie: Optional[str] = None, dob: Optional[str] = None, 
               ranking: Optional[int] = None, stars: Optional[float] = None) -> Optional[User]:
    """Update a user's information"""
    db_user = get_user(db, user_id)
    if db_user:
        if username is not None:
            db_user.username = username
        if email is not None:
            db_user.email = email
        if id_card_no is not None:
            db_user.id_card_no = id_card_no
        if hobbie is not None:
            db_user.hobbie = hobbie
        if dob is not None:
            db_user.dob = dob
        if ranking is not None:
            db_user.ranking = ranking
        if stars is not None:
            db_user.stars = stars
        db.commit()
        db.refresh(db_user)
    return db_user


def delete_user(db: Session, user_id: int) -> bool:
    """Delete a user"""
    db_user = get_user(db, user_id)
    if db_user:
        db.delete(db_user)
        db.commit()
        return True
    return False


# Post CRUD operations
def create_post(db: Session, title: str, content: str, user_id: int) -> Post:
    """Create a new post"""
    db_post = Post(title=title, content=content, user_id=user_id)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post


def get_post(db: Session, post_id: int) -> Optional[Post]:
    """Get a post by ID"""
    return db.query(Post).filter(Post.id == post_id).first()


def get_posts(db: Session, skip: int = 0, limit: int = 100) -> List[Post]:
    """Get all posts with pagination"""
    return db.query(Post).offset(skip).limit(limit).all()


def get_user_posts(db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[Post]:
    """Get all posts by a specific user"""
    return db.query(Post).filter(Post.user_id == user_id).offset(skip).limit(limit).all()


def update_post(db: Session, post_id: int, title: Optional[str] = None, content: Optional[str] = None) -> Optional[Post]:
    """Update a post's information"""
    db_post = get_post(db, post_id)
    if db_post:
        if title is not None:
            db_post.title = title
        if content is not None:
            db_post.content = content
        db.commit()
        db.refresh(db_post)
    return db_post


def delete_post(db: Session, post_id: int) -> bool:
    """Delete a post"""
    db_post = get_post(db, post_id)
    if db_post:
        db.delete(db_post)
        db.commit()
        return True
    return False