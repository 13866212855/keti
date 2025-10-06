# Keti项目

## 项目简介

这是一个用于管理和展示《"DeepSeek"赋能农村中学课堂教学的路径研究》课题实施步骤的H5 Web应用。该应用采用前后端分离架构，提供公开的课题展示页面和受密码保护的管理后台。

## 技术栈

- **后端**: Python Flask + SQLite
- **前端**: Vue.js 3 + Element Plus
- **数据库**: SQLite (project.db)
- **架构**: 前后端分离的单页应用(SPA)

## 功能特性

### 公开展示页面
- 课题首页：展示三个主要阶段入口
- 阶段详情页：列表展示各阶段下的具体任务
- 任务详情页：展示任务完整信息和实施结果

### 管理后台
- 管理员登录认证 (admin/admin123)
- 任务结果编辑：修改场景描述和总结内容
- 图片管理：上传、删除任务相关图片

## 如何开始

### 环境要求
- Python 3.8+
- Node.js 16+
- npm 或 yarn

### 1. 安装后端依赖
```bash
pip install -r requirements.txt
```

### 2. 初始化数据库
```bash
python init_db.py
```

### 3. 启动后端服务
```bash
python app.py
```
后端服务将在 http://localhost:5000 启动

### 4. 安装前端依赖
```bash
npm install
```

### 5. 启动前端开发服务器
```bash
npm run serve
```
前端应用将在 http://localhost:8080 启动

### 6. 访问应用
- 公开页面: http://localhost:8080
- 管理后台: http://localhost:8080/admin
- 管理员账号: admin / admin123

## Docker 部署

### 使用自动化脚本部署（推荐）
项目提供了自动化部署脚本，可以一键完成Docker镜像构建和容器部署：

```bash
# Windows环境
.\redeploy.bat
```

该脚本会自动完成以下步骤：
1. 构建新的临时镜像
2. 停止并删除旧容器
3. 删除旧镜像
4. 重命名新镜像
5. 启动新容器

### 手动部署
如果需要手动部署，可以使用以下命令：

```bash
# 构建镜像
docker build -t keti .

# 运行容器
docker run -d --name keti -p 7604:8080 keti
```

部署完成后，应用将在 http://localhost:7604 可访问

## 项目结构

```
keti/
├── app.py                 # Flask后端主应用
├── init_db.py            # 数据库初始化脚本
├── requirements.txt      # Python依赖
├── package.json          # Node.js依赖
├── vue.config.js         # Vue配置文件
├── Dockerfile           # Docker构建文件
├── restart.bat          # 开发环境启动脚本
├── redeploy.bat         # Docker重新部署脚本
├── public/              # 静态资源
│   └── index.html
├── src/                 # Vue.js源码
│   ├── main.js
│   ├── App.vue
│   ├── router/
│   ├── api/
│   └── views/
├── uploads/             # 图片上传目录
└── project.db           # SQLite数据库文件
```

## 开发说明

### 后端API
- 公共API: `/api/stages`, `/api/stages/{id}/tasks`, `/api/tasks/{id}`
- 管理API: `/api/admin/login`, `/api/admin/tasks`, `/api/admin/tasks/{id}`

### 数据库表结构
- `stages`: 课题阶段表
- `tasks`: 任务表
- `task_images`: 任务图片表
- `users`: 用户表

### 前端路由
- `/`: 首页
- `/stage/{id}`: 阶段详情
- `/task/{id}`: 任务详情
- `/admin`: 管理员登录
- `/admin/dashboard`: 管理后台
- `/admin/task/{id}/edit`: 任务编辑

## 许可证

本项目仅用于学术研究目的。