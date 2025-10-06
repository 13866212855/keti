# API 文档

## 基础信息

- **基础URL**: `http://localhost:5000/api`
- **数据格式**: JSON
- **字符编码**: UTF-8

## 公共API接口

### 1. 获取所有阶段

**接口地址**: `GET /stages`

**请求方法**: GET

**请求参数**: 无

**响应格式**: JSON

**响应示例**:
```json
{
  "stages": [
    {
      "id": 1,
      "name": "第一阶段：准备与启动阶段",
      "time_range": "2025年9月",
      "main_goal": "完成团队思想统一与技能准备，确保课题顺利启动",
      "task_count": 1
    }
  ]
}
```

**状态码**:
- `200 OK`: 请求成功
- `500 Internal Server Error`: 服务器内部错误

### 2. 获取指定阶段的任务列表

**接口地址**: `GET /stages/{stage_id}/tasks`

**请求方法**: GET

**请求参数**:
- `stage_id` (路径参数): 阶段ID，整数类型

**响应格式**: JSON

**响应示例**:
```json
{
  "tasks": [
    {
      "id": 1,
      "task_code": "1.1",
      "name": "课题启动暨第一次全员工作会议",
      "goal": "统一思想，明确分工，部署第一学期工作。",
      "person_in_charge": "刘家阳, 龚明超",
      "deadline": "2025年9月中旬",
      "stage_id": 1,
      "has_result": false
    }
  ]
}
```

**状态码**:
- `200 OK`: 请求成功
- `404 Not Found`: 阶段不存在
- `500 Internal Server Error`: 服务器内部错误

### 3. 获取任务详情

**接口地址**: `GET /tasks/{task_id}`

**请求方法**: GET

**请求参数**:
- `task_id` (路径参数): 任务ID，整数类型

**响应格式**: JSON

**响应示例**:
```json
{
  "id": 1,
  "task_code": "1.1",
  "name": "课题启动暨第一次全员工作会议",
  "goal": "统一思想，明确分工，部署第一学期工作。",
  "actions": "1. 主持召开，领导动员；2. 解读分工细则；3. 介绍实施步骤；4. 建立沟通机制。",
  "person_in_charge": "刘家阳, 龚明超",
  "expected_output": "会议纪要，全体成员确认分工，第一学期工作台账。",
  "deadline": "2025年9月中旬",
  "result_summary": "会议成功召开，全体成员参与积极",
  "result_description": "详细的实施过程描述...",
  "stage": {
    "id": 1,
    "name": "第一阶段：准备与启动阶段"
  },
  "images": [
    {
      "id": 1,
      "path": "task_1_image_1.jpg"
    }
  ]
}
```

**状态码**:
- `200 OK`: 请求成功
- `404 Not Found`: 任务不存在
- `500 Internal Server Error`: 服务器内部错误

## 管理员API接口

### 1. 管理员登录

**接口地址**: `POST /admin/login`

**请求方法**: POST

**请求参数** (JSON格式):
```json
{
  "username": "admin",
  "password": "admin123"
}
```

**响应格式**: JSON

**响应示例**:
```json
{
  "message": "登录成功",
  "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

**状态码**:
- `200 OK`: 登录成功
- `401 Unauthorized`: 用户名或密码错误
- `400 Bad Request`: 请求参数错误

### 2. 获取所有任务（管理员）

**接口地址**: `GET /admin/tasks`

**请求方法**: GET

**请求头**:
```
Authorization: Bearer {token}
```

**请求参数**: 无

**响应格式**: JSON

**响应示例**:
```json
{
  "tasks": [
    {
      "id": 1,
      "task_code": "1.1",
      "name": "课题启动暨第一次全员工作会议",
      "stage_name": "第一阶段：准备与启动阶段",
      "has_result": true,
      "result_summary": "会议成功召开"
    }
  ]
}
```

**状态码**:
- `200 OK`: 请求成功
- `401 Unauthorized`: 未授权或token无效
- `500 Internal Server Error`: 服务器内部错误

### 3. 更新任务结果

**接口地址**: `PUT /admin/tasks/{task_id}`

**请求方法**: PUT

**请求头**:
```
Authorization: Bearer {token}
```

**请求参数** (JSON格式):
```json
{
  "result_summary": "任务总结概述",
  "result_description": "详细的场景描述和实施过程"
}
```

**响应格式**: JSON

**响应示例**:
```json
{
  "message": "任务更新成功"
}
```

**状态码**:
- `200 OK`: 更新成功
- `400 Bad Request`: 请求参数错误
- `401 Unauthorized`: 未授权或token无效
- `404 Not Found`: 任务不存在
- `500 Internal Server Error`: 服务器内部错误

### 4. 上传任务图片

**接口地址**: `POST /admin/tasks/{task_id}/images`

**请求方法**: POST

**请求头**:
```
Authorization: Bearer {token}
Content-Type: multipart/form-data
```

**请求参数**:
- `image` (文件): 图片文件，支持 jpg, jpeg, png, gif 格式，最大5MB

**响应格式**: JSON

**响应示例**:
```json
{
  "message": "图片上传成功",
  "image": {
    "id": 1,
    "path": "task_1_image_1.jpg"
  }
}
```

**状态码**:
- `200 OK`: 上传成功
- `400 Bad Request`: 文件格式不支持或文件过大
- `401 Unauthorized`: 未授权或token无效
- `404 Not Found`: 任务不存在
- `500 Internal Server Error`: 服务器内部错误

### 5. 删除任务图片

**接口地址**: `DELETE /admin/images/{image_id}`

**请求方法**: DELETE

**请求头**:
```
Authorization: Bearer {token}
```

**请求参数**:
- `image_id` (路径参数): 图片ID，整数类型

**响应格式**: JSON

**响应示例**:
```json
{
  "message": "图片删除成功"
}
```

**状态码**:
- `200 OK`: 删除成功
- `401 Unauthorized`: 未授权或token无效
- `404 Not Found`: 图片不存在
- `500 Internal Server Error`: 服务器内部错误

## 错误响应格式

所有错误响应都遵循以下格式：

```json
{
  "error": "错误描述信息"
}
```

## 认证说明

管理员API需要在请求头中携带JWT token：

```
Authorization: Bearer {token}
```

token通过管理员登录接口获取，有效期为24小时。

## 文件上传说明

### 支持的图片格式
- JPG/JPEG
- PNG
- GIF

### 文件大小限制
- 最大文件大小：5MB

### 存储路径
- 上传的图片存储在服务器的 `uploads/` 目录下
- 访问路径：`http://localhost:5000/uploads/{filename}`

## 示例请求

### 使用curl获取阶段列表
```bash
curl -X GET http://localhost:5000/api/stages
```

### 使用curl管理员登录
```bash
curl -X POST http://localhost:5000/api/admin/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

### 使用curl上传图片
```bash
curl -X POST http://localhost:5000/api/admin/tasks/1/images \
  -H "Authorization: Bearer {token}" \
  -F "image=@/path/to/image.jpg"
```