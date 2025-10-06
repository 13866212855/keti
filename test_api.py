#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

from app import app, db, Stage

def test_api():
    print(f"DATABASE_URL: {os.getenv('DATABASE_URL')}")
    print(f"Flask app DATABASE_URI: {app.config['SQLALCHEMY_DATABASE_URI']}")
    print(f"Current working directory: {os.getcwd()}")
    
    # 检查数据库文件是否存在
    db_path = 'instance/project.db'
    if os.path.exists(db_path):
        print(f"Database file exists: {db_path}")
    else:
        print(f"Database file does not exist: {db_path}")
    
    with app.app_context():
        try:
            # 测试数据库连接
            stages = Stage.query.all()
            print(f"Found {len(stages)} stages in database")
            
            for stage in stages:
                print(f"Stage: {stage.name} - {stage.main_goal}")
            
            print("Database connection test successful!")
            return True
        except Exception as e:
            print(f"Database connection failed: {e}")
            return False

if __name__ == '__main__':
    test_api()