#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("Environment variables:")
print(f"DATABASE_URL: {os.getenv('DATABASE_URL')}")
print(f"Current working directory: {os.getcwd()}")

# Test Flask app configuration
try:
    from app import app
    print(f"Flask app DATABASE_URI: {app.config['SQLALCHEMY_DATABASE_URI']}")
    
    # Test database connection
    from app import db
    with app.app_context():
        print("Testing database connection...")
        # Check if database file exists
        db_path = app.config['SQLALCHEMY_DATABASE_URI'].replace('sqlite:///', '')
        print(f"Database path: {db_path}")
        print(f"Database file exists: {os.path.exists(db_path)}")
        
        # Try to connect
        db.engine.connect()
        print("Database connection successful!")
        
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()