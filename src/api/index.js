import axios from 'axios'

const API_BASE_URL = 'http://localhost:5000/api'

// 创建axios实例
const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000
})

// 请求拦截器
api.interceptors.request.use(
  config => {
    const token = localStorage.getItem('admin_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  error => {
    return Promise.reject(error)
  }
)

// 响应拦截器
api.interceptors.response.use(
  response => {
    return response.data
  },
  error => {
    if (error.response?.status === 401) {
      localStorage.removeItem('admin_token')
      window.location.href = '/admin'
    }
    return Promise.reject(error)
  }
)

// 公共API
export const publicAPI = {
  // 获取所有阶段
  getStages: () => api.get('/stages'),
  
  // 获取阶段下的任务
  getStageTasks: (stageId) => api.get(`/stages/${stageId}/tasks`),
  
  // 获取任务详情
  getTask: (taskId) => api.get(`/tasks/${taskId}`)
}

// 管理员API
export const adminAPI = {
  // 登录
  login: (credentials) => api.post('/admin/login', credentials),
  
  // 获取所有任务
  getTasks: () => api.get('/admin/tasks'),
  
  // 更新任务
  updateTask: (taskId, data) => api.put(`/admin/tasks/${taskId}`, data),
  
  // 上传图片
  uploadImage: (taskId, file) => {
    const formData = new FormData()
    formData.append('file', file)
    return api.post(`/admin/tasks/${taskId}/images`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
  },
  
  // 删除图片
  deleteImage: (imageId) => api.delete(`/admin/images/${imageId}`)
}

export default api