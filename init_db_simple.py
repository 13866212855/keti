#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sqlite3
from werkzeug.security import generate_password_hash

def init_database():
    """简化的数据库初始化脚本"""
    print("开始初始化数据库...")
    
    # 确保instance目录存在
    os.makedirs('instance', exist_ok=True)
    print("instance目录已创建")
    
    # 直接使用sqlite3创建数据库
    db_path = '/app/instance/project.db'
    
    # 删除现有数据库文件
    if os.path.exists(db_path):
        os.remove(db_path)
        print("已删除现有数据库文件")
    
    # 创建新的数据库连接
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    print("数据库连接已建立")
    
    # 创建表结构
    print("创建stages表...")
    cursor.execute('''
        CREATE TABLE stages (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            time_range TEXT,
            main_goal TEXT
        )
    ''')
    
    print("创建tasks表...")
    cursor.execute('''
        CREATE TABLE tasks (
            id INTEGER PRIMARY KEY,
            task_code TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            goal TEXT,
            actions TEXT,
            person_in_charge TEXT,
            expected_output TEXT,
            deadline TEXT,
            stage_id INTEGER NOT NULL,
            result_summary TEXT,
            result_description TEXT,
            FOREIGN KEY (stage_id) REFERENCES stages (id)
        )
    ''')
    
    print("创建task_images表...")
    cursor.execute('''
        CREATE TABLE task_images (
            id INTEGER PRIMARY KEY,
            image_path TEXT NOT NULL,
            task_id INTEGER NOT NULL,
            FOREIGN KEY (task_id) REFERENCES tasks (id)
        )
    ''')
    
    print("创建users表...")
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    ''')
    
    # 插入管理员用户
    print("插入管理员用户...")
    admin_password_hash = generate_password_hash('admin123')
    cursor.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', 
                   ('admin', admin_password_hash))
    
    # 插入阶段数据
    print("插入阶段数据...")
    stages_data = [
        ('准备与启动阶段', '2025年9月', '统一思想，明确分工，部署第一学期工作'),
        ('实施与迭代阶段', '2025年9月 - 2026年7月', '开展DeepSeek应用培训，开发精品案例，进行教学实践'),
        ('总结与成果凝练阶段', '2026年05月 - 2026年07月', '数据分析，成果撰写，结题材料整理')
    ]
    
    for stage in stages_data:
        cursor.execute('INSERT INTO stages (name, time_range, main_goal) VALUES (?, ?, ?)', stage)
    
    # 插入任务数据
    print("插入任务数据...")
    tasks_data = [
        # 阶段一：准备与启动阶段
        ('1.1', '课题启动暨第一次全员工作会议', '统一思想，明确分工，部署第一学期工作', '1. 主持召开，领导动员；2. 解读分工细则；3. 介绍实施步骤；4. 建立沟通机制', '刘家阳, 龚明超', '会议纪要，全体成员确认分工，第一学期工作台账', '2025年9月中旬', 1, '', ''),
        
        # 阶段二：实施与迭代阶段
        ('2.1', '第一轮"DeepSeek应用与教学融合"集中培训', '确保所有成员掌握DeepSeek核心应用技能', '1. 设计培训内容；2. 开展2-3次集中培训；3. 进行技能考核', '白金, 王中旭, 刘家阳', '全套培训材料，成员培训考核记录', '2025年10月底', 2, '', ''),
        ('2.2', '第一个跨学科精品案例《函数的概念：从抽象到"可见"》开发与实践', '打造第一个精品案例，跑通完整流程', '1. 数学组主导教学设计；2. 信息技术组提供技术支持；3. 数学组进行教学实践；4. 物理组进行课堂观察；5. 数学组撰写反思日志', '陈家发, 王冰悦, 赵开文, 储畅', '《函数的概念》精品案例包V1.0，课堂观察记录，教学反思日志', '2025年12月中旬', 2, '', ''),
        ('2.3', '第一学期总结与中期评估', '总结经验，形成中期报告，规划第二轮研究', '1. 收集整理过程性资料；2. 召开学期总结研讨会；3. 撰写《第一轮教学实践改进报告》', '刘家阳, 陈秀云', '完整的学期过程资料档案，中期评估报告', '2026年1月底', 2, '', ''),
        ('2.4', '第二轮"优化Prompt与PBL设计"深化培训', '提升成员的AI交互与PBL设计能力', '1. 分享优秀Prompt技巧；2. 专题研讨DeepSeek与PBL的深度融合', '刘家阳', '深化培训材料，成员学习心得', '2026年3月初', 2, '', ''),
        ('2.5', '多学科本土化案例开发与实践', '完成2-3个新的跨学科案例，扩大研究覆盖面', '1. 信息技术组和物理组牵头开发新案例；2. 体育组等同步探索；3. 各小组开展教学实践', '白金, 王中旭, 赵开文, 储畅, 姚闯', '2-3个新的精品案例包V1.0，丰富的课堂观察数据', '2026年5月底', 2, '', ''),
        ('2.6', '校内阶段性成果展示公开课', '展示研究成果，接受校内检验', '1. 推选1-2个精品案例进行公开课展示；2. 协调安排与宣传报道；3. 组织评课和研讨', '王家东, 龚明超, 授课教师', '公开课教学材料，评课记录，新闻宣传稿', '2026年6月中旬', 2, '', ''),
        
        # 阶段三：总结与成果凝练阶段
        ('3.1', '数据总分析与效果循证', '对所有收集的数据进行科学分析，形成结论', '1. 全面分析问卷、观察量表、学生作品等数据；2. 撰写《效果循证分析与评价报告》', '陈秀云, 刘家阳', '完整的数据分析报告', '2026年6月底', 3, '', ''),
        ('3.2', '核心成果撰写与汇编', '将研究过程物化为可推广的最终成果', '1. 撰写《实践操作手册》和结题总报告；2. 汇编《精品案例库》；3. 撰写《伦理指引》等；4. 撰写学术论文', '刘家阳及各分工负责人', '所有预期成果的完整初稿', '2026年7月上旬', 3, '', ''),
        ('3.3', '结题材料整理与提交', '按要求整理并正式提交所有结题材料', '1. 整理全套结题档案；2. 提供经费使用决算报告；3. 最终审核、签字；4. 按时提交', '刘家阳, 陈秀云, 吴培富', '全套规范的结题材料', '2026年7月23日前', 3, '', '')
    ]
    
    for task in tasks_data:
        cursor.execute('''INSERT INTO tasks 
                         (task_code, name, goal, actions, person_in_charge, expected_output, deadline, stage_id, result_summary, result_description) 
                         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''', task)
    
    # 提交更改并关闭连接
    conn.commit()
    print("数据已提交")
    
    # 验证数据是否插入成功
    cursor.execute("SELECT COUNT(*) FROM stages")
    stage_count = cursor.fetchone()[0]
    print(f"stages表中有 {stage_count} 条记录")
    
    cursor.execute("SELECT COUNT(*) FROM users")
    user_count = cursor.fetchone()[0]
    print(f"users表中有 {user_count} 条记录")
    
    conn.close()
    print("数据库初始化完成！")

if __name__ == '__main__':
    init_database()