from flask import Flask, request, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_jwt_extended import JWTManager, jwt_required, create_access_token, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
from datetime import timedelta
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

app = Flask(__name__)

# 配置
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-here')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:////app/instance/project.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'jwt-secret-key-here')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# 初始化扩展
db = SQLAlchemy(app)
jwt = JWTManager(app)
CORS(app)

# 确保上传目录存在
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# 数据库模型
class Stage(db.Model):
    __tablename__ = 'stages'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.Text, nullable=False)
    time_range = db.Column(db.Text)
    main_goal = db.Column(db.Text)
    
    # 关系
    tasks = db.relationship('Task', backref='stage', lazy=True)

class Task(db.Model):
    __tablename__ = 'tasks'
    
    id = db.Column(db.Integer, primary_key=True)
    task_code = db.Column(db.Text, unique=True, nullable=False)
    name = db.Column(db.Text, nullable=False)
    goal = db.Column(db.Text)
    actions = db.Column(db.Text)
    person_in_charge = db.Column(db.Text)
    expected_output = db.Column(db.Text)
    deadline = db.Column(db.Text)
    stage_id = db.Column(db.Integer, db.ForeignKey('stages.id'), nullable=False)
    result_summary = db.Column(db.Text)
    result_description = db.Column(db.Text)
    
    # 关系
    images = db.relationship('TaskImage', backref='task', lazy=True, cascade='all, delete-orphan')

class TaskImage(db.Model):
    __tablename__ = 'task_images'
    
    id = db.Column(db.Integer, primary_key=True)
    image_path = db.Column(db.Text, nullable=False)
    task_id = db.Column(db.Integer, db.ForeignKey('tasks.id'), nullable=False)

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.Text, unique=True, nullable=False)
    password_hash = db.Column(db.Text, nullable=False)

# API路由

# 公共API - 获取所有阶段
@app.route('/api/stages', methods=['GET'])
def get_stages():
    stages = Stage.query.all()
    return jsonify([{
        'id': stage.id,
        'name': stage.name,
        'time_range': stage.time_range,
        'main_goal': stage.main_goal
    } for stage in stages])

# 公共API - 获取某阶段的所有任务
@app.route('/api/stages/<int:stage_id>/tasks', methods=['GET'])
def get_stage_tasks(stage_id):
    tasks = Task.query.filter_by(stage_id=stage_id).all()
    return jsonify([{
        'id': task.id,
        'task_code': task.task_code,
        'name': task.name,
        'goal': task.goal,
        'actions': task.actions,
        'person_in_charge': task.person_in_charge,
        'expected_output': task.expected_output,
        'deadline': task.deadline,
        'result_summary': task.result_summary,
        'result_description': task.result_description
    } for task in tasks])

# 公共API - 获取单个任务详情
@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = Task.query.get_or_404(task_id)
    images = [{'id': img.id, 'path': img.image_path} for img in task.images]
    
    return jsonify({
        'id': task.id,
        'task_code': task.task_code,
        'name': task.name,
        'goal': task.goal,
        'actions': task.actions,
        'person_in_charge': task.person_in_charge,
        'expected_output': task.expected_output,
        'deadline': task.deadline,
        'result_summary': task.result_summary,
        'result_description': task.result_description,
        'images': images,
        'stage': {
            'id': task.stage.id,
            'name': task.stage.name
        }
    })

# 管理员登录
@app.route('/api/admin/login', methods=['POST'])
def admin_login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    user = User.query.filter_by(username=username).first()
    
    if user and check_password_hash(user.password_hash, password):
        access_token = create_access_token(identity=username)
        return jsonify({'access_token': access_token})
    
    return jsonify({'message': '用户名或密码错误'}), 401

# 管理员API - 获取所有任务
@app.route('/api/admin/tasks', methods=['GET'])
@jwt_required()
def admin_get_tasks():
    tasks = Task.query.all()
    return jsonify([{
        'id': task.id,
        'task_code': task.task_code,
        'name': task.name,
        'stage_name': task.stage.name,
        'result_summary': task.result_summary,
        'result_description': task.result_description
    } for task in tasks])

# 管理员API - 更新任务结果
@app.route('/api/admin/tasks/<int:task_id>', methods=['PUT'])
@jwt_required()
def admin_update_task(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json()
    
    task.result_summary = data.get('result_summary', task.result_summary)
    task.result_description = data.get('result_description', task.result_description)
    
    db.session.commit()
    
    return jsonify({'message': '任务更新成功'})

# 管理员API - 上传图片
@app.route('/api/admin/tasks/<int:task_id>/images', methods=['POST'])
@jwt_required()
def admin_upload_image(task_id):
    task = Task.query.get_or_404(task_id)
    
    if 'file' not in request.files:
        return jsonify({'message': '没有文件'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'message': '没有选择文件'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # 添加时间戳避免文件名冲突
        import time
        filename = f"{int(time.time())}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # 保存到数据库
        task_image = TaskImage(image_path=filename, task_id=task_id)
        db.session.add(task_image)
        db.session.commit()
        
        return jsonify({
            'message': '图片上传成功',
            'image': {'id': task_image.id, 'path': filename}
        })
    
    return jsonify({'message': '不支持的文件类型'}), 400

# 管理员API - 删除图片
@app.route('/api/admin/images/<int:image_id>', methods=['DELETE'])
@jwt_required()
def admin_delete_image(image_id):
    image = TaskImage.query.get_or_404(image_id)
    
    # 删除文件
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], image.image_path)
    if os.path.exists(filepath):
        os.remove(filepath)
    
    # 删除数据库记录
    db.session.delete(image)
    db.session.commit()
    
    return jsonify({'message': '图片删除成功'})

# 静态文件服务 - 图片
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

def allowed_file(filename):
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

if __name__ == '__main__':
    # 确保instance目录存在
    os.makedirs('instance', exist_ok=True)
    
    with app.app_context():
        # 不使用db.create_all()，因为数据库已经通过init_db_simple.py初始化
        pass
    app.run(debug=False, host='0.0.0.0', port=5000)