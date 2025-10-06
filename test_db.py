#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("Environment variables:")
print(f"DATABASE_URL: {os.getenv('DATABASE_URL')}")
print(f"Current working directory: {os.getcwd()}")

# Test SQLite connection
import sqlite3
try:
    db_path = 'instance/project.db'
    print(f"Trying to connect to: {db_path}")
    conn = sqlite3.connect(db_path)
    print("SQLite connection successful!")
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print(f"Tables found: {tables}")
    conn.close()
except Exception as e:
    print(f"SQLite connection failed: {e}")

# Test SQLAlchemy connection
try:
    from app import app, db
    with app.app_context():
        print("Testing SQLAlchemy connection...")
        # 使用新版本的SQLAlchemy API
        with db.engine.connect() as connection:
            result = connection.execute(db.text("SELECT 1"))
            print("SQLAlchemy connection successful!")
except Exception as e:
    print(f"SQLAlchemy connection failed: {e}")