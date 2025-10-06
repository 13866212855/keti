#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from app import app, db, Stage, Task, User
from werkzeug.security import generate_password_hash

def init_database():
    """初始化数据库并填充数据"""
    with app.app_context():
        # 确保instance目录存在
        os.makedirs('instance', exist_ok=True)
        
        # 删除所有表并重新创建
        db.drop_all()
        db.create_all()
        
        # 创建管理员用户
        admin_user = User(
            username='admin',
            password_hash=generate_password_hash('admin123')
        )
        db.session.add(admin_user)
        
        # 创建阶段数据
        stages_data = [
            {
                'name': '阶段一：准备与启动阶段',
                'time_range': '2025年9月',
                'main_goal': '统一思想，明确分工，完成团队思想统一与技能准备'
            },
            {
                'name': '阶段二：实施与迭代阶段',
                'time_range': '2025年9月 - 2026年7月',
                'main_goal': '开展DeepSeek应用培训，实施跨学科教学案例开发与实践'
            },
            {
                'name': '阶段三：总结与成果凝练阶段',
                'time_range': '2026年05月 - 2026年07月',
                'main_goal': '数据分析，成果总结，形成可推广的研究成果'
            }
        ]
        
        stages = []
        for stage_data in stages_data:
            stage = Stage(**stage_data)
            db.session.add(stage)
            stages.append(stage)
        
        db.session.flush()  # 获取stage的id
        
        # 创建任务数据
        tasks_data = [
            # 阶段一任务
            {
                'task_code': '1.1',
                'name': '课题启动暨第一次全员工作会议',
                'goal': '统一思想，明确分工，部署第一学期工作。',
                'actions': '1. 主持召开，领导动员；2. 解读分工细则；3. 介绍实施步骤；4. 建立沟通机制。',
                'person_in_charge': '刘家阳, 龚明超',
                'expected_output': '会议纪要，全体成员确认分工，第一学期工作台账。',
                'deadline': '2025年9月中旬',
                'stage_id': stages[0].id
            },
            
            # 阶段二任务
            {
                'task_code': '2.1',
                'name': '第一轮"DeepSeek应用与教学融合"集中培训',
                'goal': '确保所有成员掌握DeepSeek核心应用技能。',
                'actions': '1. 设计培训内容；2. 开展2-3次集中培训；3. 进行技能考核。',
                'person_in_charge': '白金, 王中旭, 刘家阳',
                'expected_output': '全套培训材料，成员培训考核记录。',
                'deadline': '2025年10月底',
                'stage_id': stages[1].id
            },
            {
                'task_code': '2.2',
                'name': '第一个跨学科精品案例《函数的概念：从抽象到"可见"》开发与实践',
                'goal': '打造第一个精品案例，跑通完整流程。',
                'actions': '1. 数学组主导教学设计；2. 信息技术组提供技术支持；3. 数学组进行教学实践；4. 物理组进行课堂观察；5. 数学组撰写反思日志。',
                'person_in_charge': '陈家发, 王冰悦, 赵开文, 储畅',
                'expected_output': '《函数的概念》精品案例包V1.0，课堂观察记录，教学反思日志。',
                'deadline': '2025年12月中旬',
                'stage_id': stages[1].id
            },
            {
                'task_code': '2.3',
                'name': '第一学期总结与中期评估',
                'goal': '总结经验，形成中期报告，规划第二轮研究。',
                'actions': '1. 收集整理过程性资料；2. 召开学期总结研讨会；3. 撰写《第一轮教学实践改进报告》。',
                'person_in_charge': '刘家阳, 陈秀云',
                'expected_output': '完整的学期过程资料档案，中期评估报告。',
                'deadline': '2026年1月底',
                'stage_id': stages[1].id
            },
            {
                'task_code': '2.4',
                'name': '第二轮"优化Prompt与PBL设计"深化培训',
                'goal': '提升成员的AI交互与PBL设计能力。',
                'actions': '1. 分享优秀Prompt技巧；2. 专题研讨DeepSeek与PBL的深度融合。',
                'person_in_charge': '刘家阳',
                'expected_output': '深化培训材料，成员学习心得。',
                'deadline': '2026年3月初',
                'stage_id': stages[1].id
            },
            {
                'task_code': '2.5',
                'name': '多学科本土化案例开发与实践',
                'goal': '完成2-3个新的跨学科案例，扩大研究覆盖面。',
                'actions': '1. 信息技术组和物理组牵头开发新案例；2. 体育组等同步探索；3. 各小组开展教学实践。',
                'person_in_charge': '白金, 王中旭, 赵开文, 储畅, 姚闯',
                'expected_output': '2-3个新的精品案例包V1.0，丰富的课堂观察数据。',
                'deadline': '2026年5月底',
                'stage_id': stages[1].id
            },
            {
                'task_code': '2.6',
                'name': '校内阶段性成果展示公开课',
                'goal': '展示研究成果，接受校内检验。',
                'actions': '1. 推选1-2个精品案例进行公开课展示；2. 协调安排与宣传报道；3. 组织评课和研讨。',
                'person_in_charge': '王家东, 龚明超, 授课教师',
                'expected_output': '公开课教学材料，评课记录，新闻宣传稿。',
                'deadline': '2026年6月中旬',
                'stage_id': stages[1].id
            },
            
            # 阶段三任务
            {
                'task_code': '3.1',
                'name': '数据总分析与效果循证',
                'goal': '对所有收集的数据进行科学分析，形成结论。',
                'actions': '1. 全面分析问卷、观察量表、学生作品等数据；2. 撰写《效果循证分析与评价报告》。',
                'person_in_charge': '陈秀云, 刘家阳',
                'expected_output': '完整的数据分析报告。',
                'deadline': '2026年6月底',
                'stage_id': stages[2].id
            },
            {
                'task_code': '3.2',
                'name': '核心成果撰写与汇编',
                'goal': '将研究过程物化为可推广的最终成果。',
                'actions': '1. 撰写《实践操作手册》和结题总报告；2. 汇编《精品案例库》；3. 撰写《伦理指引》等；4. 撰写学术论文。',
                'person_in_charge': '刘家阳及各分工负责人',
                'expected_output': '所有预期成果的完整初稿。',
                'deadline': '2026年7月上旬',
                'stage_id': stages[2].id
            },
            {
                'task_code': '3.3',
                'name': '结题材料整理与提交',
                'goal': '按要求整理并正式提交所有结题材料。',
                'actions': '1. 整理全套结题档案；2. 提供经费使用决算报告；3. 最终审核、签字；4. 按时提交。',
                'person_in_charge': '刘家阳, 陈秀云, 吴培富',
                'expected_output': '全套规范的结题材料。',
                'deadline': '2026年7月23日前',
                'stage_id': stages[2].id
            }
        ]
        
        for task_data in tasks_data:
            task = Task(**task_data)
            db.session.add(task)
        
        # 提交所有更改
        db.session.commit()
        
        print("数据库初始化完成！")
        print("管理员账号: admin")
        print("管理员密码: admin123")
        print(f"已创建 {len(stages_data)} 个阶段")
        print(f"已创建 {len(tasks_data)} 个任务")

if __name__ == '__main__':
    init_database()