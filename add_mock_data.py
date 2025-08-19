#!/usr/bin/env python3
"""
Script to add mock users and posts to the database.
This script creates sample data for testing the application.
"""

import random
from datetime import datetime, date, timedelta
from sqlalchemy.orm import Session

from db import SessionLocal
from crud import create_user, create_post, get_users
from logger import logger


# Mock data
USERNAMES = [
    "alice_wonder", "bob_builder", "charlie_brown", "diana_prince", "edward_cullen",
    "fiona_shrek", "george_curious", "hannah_montana", "ivan_terrible", "jane_doe",
    "kevin_mccallister", "luna_lovegood", "mario_bros", "nancy_drew", "oscar_wilde",
    "peter_parker", "quinn_harley", "rachel_green", "steve_jobs", "tony_stark"
]

EMAILS = [
    "alice@example.com", "bob@example.com", "charlie@example.com", "diana@example.com", "edward@example.com",
    "fiona@example.com", "george@example.com", "hannah@example.com", "ivan@example.com", "jane@example.com",
    "kevin@example.com", "luna@example.com", "mario@example.com", "nancy@example.com", "oscar@example.com",
    "peter@example.com", "quinn@example.com", "rachel@example.com", "steve@example.com", "tony@example.com"
]

HOBBIES = [
    "Reading", "Gaming", "Cooking", "Photography", "Traveling", "Music", "Sports", "Art", "Gardening", "Writing",
    "Dancing", "Swimming", "Hiking", "Cycling", "Yoga", "Chess", "Fishing", "Painting", "Singing", "Programming"
]

POST_TITLES = [
    "My Journey into Web Development", "10 Tips for Better Coding", "The Future of AI", "Learning Python the Hard Way",
    "Why I Love Open Source", "Building My First App", "Database Design Principles", "The Art of Debugging",
    "Clean Code Practices", "Agile Development Thoughts", "React vs Vue: My Experience", "Docker for Beginners",
    "Git Workflow Best Practices", "API Design Guidelines", "Testing Strategies", "Performance Optimization Tips",
    "Security in Web Apps", "Mobile Development Journey", "Cloud Computing Basics", "DevOps Culture"
]

POST_CONTENTS = [
    "This is a detailed post about my experiences and learnings. I want to share some insights that might help others on their journey.",
    "Here are some practical tips and tricks I've learned over the years. These have really helped me become more productive.",
    "I've been thinking about this topic for a while now, and I wanted to share my thoughts and get some feedback from the community.",
    "This tutorial covers the basics and some advanced concepts. I hope it helps beginners get started with this technology.",
    "After working on several projects, I've noticed some common patterns and anti-patterns. Let me share what I've learned.",
    "I recently completed a challenging project and wanted to document the process and lessons learned for future reference.",
    "This is a comprehensive guide based on my experience. I've tried to cover all the important aspects and best practices.",
    "I've been experimenting with different approaches and wanted to share my findings with the community.",
    "Here's a step-by-step walkthrough of how I solved this problem. I hope it helps others facing similar challenges.",
    "This post discusses some advanced concepts and techniques. It's aimed at developers with some experience in the field."
]


def generate_random_date(start_year=1980, end_year=2005):
    """Generate a random date between start_year and end_year"""
    start_date = date(start_year, 1, 1)
    end_date = date(end_year, 12, 31)
    time_between = end_date - start_date
    days_between = time_between.days
    random_days = random.randrange(days_between)
    return start_date + timedelta(days=random_days)


def generate_id_card():
    """Generate a random ID card number"""
    return f"ID{random.randint(100000, 999999)}"


def create_mock_users(db: Session, count: int = 15):
    """Create mock users"""
    logger.info(f"Creating {count} mock users...")
    
    users_data = list(zip(USERNAMES[:count], EMAILS[:count]))
    created_users = []
    
    for username, email in users_data:
        try:
            user = create_user(
                db=db,
                username=username,
                email=email,
                id_card_no=generate_id_card(),
                hobbie=random.choice(HOBBIES),
                dob=generate_random_date(),
                ranking=random.randint(1, 100),
                stars=round(random.uniform(1.0, 5.0), 1)
            )
            created_users.append(user)
            logger.info(f"Created user: {user.username} ({user.email})")
        except Exception as e:
            logger.error(f"Failed to create user {username}: {e}")
    
    return created_users


def create_mock_posts(db: Session, users, posts_per_user_range=(2, 8)):
    """Create mock posts for users"""
    logger.info("Creating mock posts...")
    
    created_posts = []
    
    for user in users:
        num_posts = random.randint(*posts_per_user_range)
        
        for _ in range(num_posts):
            try:
                title = random.choice(POST_TITLES)
                content = random.choice(POST_CONTENTS)
                
                # Add some variation to titles to avoid duplicates
                if random.random() < 0.3:
                    title += f" - Part {random.randint(1, 3)}"
                
                post = create_post(
                    db=db,
                    title=title,
                    content=content,
                    user_id=user.id
                )
                created_posts.append(post)
                logger.info(f"Created post: '{post.title}' by {user.username}")
            except Exception as e:
                logger.error(f"Failed to create post for user {user.username}: {e}")
    
    return created_posts


def main():
    """Main function to create mock data"""
    logger.info("Starting mock data creation...")
    
    # Create database session
    db = SessionLocal()
    
    try:
        # Check if users already exist
        existing_users = get_users(db, limit=1)
        if existing_users:
            logger.info("Users already exist in database. Skipping user creation.")
            logger.info("If you want to recreate data, please run recreate_db.py first.")
            users = get_users(db, limit=100)
        else:
            # Create mock users
            users = create_mock_users(db, count=15)
        
        # Create mock posts
        posts = create_mock_posts(db, users, posts_per_user_range=(3, 7))
        
        logger.info(f"Mock data creation completed!")
        logger.info(f"Total users: {len(users)}")
        logger.info(f"Total posts: {len(posts)}")
        
    except Exception as e:
        logger.error(f"Error creating mock data: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    main()