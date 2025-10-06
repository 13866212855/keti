<template>
  <div class="task-detail">
    <div class="page-header">
      <div class="container">
        <div class="breadcrumb">
          <el-breadcrumb separator="/">
            <el-breadcrumb-item @click="$router.push('/')">首页</el-breadcrumb-item>
            <el-breadcrumb-item @click="goToStage">{{ task?.stage?.name }}</el-breadcrumb-item>
            <el-breadcrumb-item>{{ task?.name }}</el-breadcrumb-item>
          </el-breadcrumb>
        </div>
        <div class="task-header">
          <div class="task-code">{{ task?.task_code }}</div>
          <div class="task-status" :class="getTaskStatusClass(task)">
            {{ getTaskStatus(task) }}
          </div>
        </div>
        <h1>{{ task?.name }}</h1>
      </div>
    </div>

    <div class="content-section" v-loading="loading">
      <div class="container">
        <div class="task-content">
          <!-- 基本信息 -->
          <div class="info-section">
            <h2>任务基本信息</h2>
            <div class="info-grid">
              <div class="info-item">
                <div class="info-label">
                  <el-icon><Target /></el-icon>
                  任务目标
                </div>
                <div class="info-value">{{ task?.goal }}</div>
              </div>
              
              <div class="info-item">
                <div class="info-label">
                  <el-icon><User /></el-icon>
                  负责人
                </div>
                <div class="info-value">{{ task?.person_in_charge }}</div>
              </div>
              
              <div class="info-item">
                <div class="info-label">
                  <el-icon><Clock /></el-icon>
                  完成时限
                </div>
                <div class="info-value">{{ task?.deadline }}</div>
              </div>
              
              <div class="info-item full-width">
                <div class="info-label">
                  <el-icon><List /></el-icon>
                  关键行动
                </div>
                <div class="info-value">{{ task?.actions }}</div>
              </div>
              
              <div class="info-item full-width">
                <div class="info-label">
                  <el-icon><Document /></el-icon>
                  预期产出
                </div>
                <div class="info-value">{{ task?.expected_output }}</div>
              </div>
            </div>
          </div>

          <!-- 实施过程结果 -->
          <div class="result-section" v-if="hasResults">
            <h2>实施过程结果</h2>
            
            <div v-if="task?.result_summary" class="result-item">
              <h3>
                <el-icon><EditPen /></el-icon>
                总结概述
              </h3>
              <div class="result-content">{{ task.result_summary }}</div>
            </div>
            
            <div v-if="task?.result_description" class="result-item">
              <h3>
                <el-icon><ChatDotRound /></el-icon>
                场景描述
              </h3>
              <div class="result-content">{{ task.result_description }}</div>
            </div>
            
            <div v-if="task?.images && task.images.length > 0" class="result-item">
              <h3>
                <el-icon><Picture /></el-icon>
                相关图片
              </h3>
              <div class="image-gallery">
                <div 
                  v-for="image in task.images" 
                  :key="image.id"
                  class="image-item"
                  @click="previewImage(image)"
                >
                  <img :src="getImageUrl(image.path)" :alt="task.name" />
                </div>
              </div>
            </div>
          </div>

          <!-- 暂无结果状态 -->
          <div v-else class="no-result-section">
            <el-empty description="该任务的实施结果暂未更新">
              <template #image>
                <el-icon size="60" color="#c0c4cc"><Document /></el-icon>
              </template>
            </el-empty>
          </div>
        </div>
      </div>
    </div>

    <!-- 图片预览 -->
    <el-dialog
      v-model="imagePreviewVisible"
      title="图片预览"
      width="80%"
      center
    >
      <div class="image-preview">
        <img :src="previewImageUrl" :alt="task?.name" />
      </div>
    </el-dialog>
  </div>
</template>

<script>
import { publicAPI } from '@/api'
import { Target, User, Clock, List, Document, EditPen, ChatDotRound } from '@element-plus/icons-vue'

export default {
  name: 'TaskDetail',
  components: {
    Target,
    User,
    Clock,
    List,
    Document,
    EditPen,
    ChatDotRound
  },
  props: {
    id: {
      type: String,
      required: true
    }
  },
  data() {
    return {
      task: null,
      loading: false,
      imagePreviewVisible: false,
      previewImageUrl: ''
    }
  },
  computed: {
    hasResults() {
      return this.task?.result_summary || 
             this.task?.result_description || 
             (this.task?.images && this.task.images.length > 0)
    }
  },
  async created() {
    await this.loadTask()
  },
  async beforeRouteUpdate(to, from, next) {
    if (to.params.id !== from.params.id) {
      await this.loadTask()
    }
    next()
  },
  methods: {
    async loadTask() {
      this.loading = true
      try {
        this.task = await publicAPI.getTask(this.id)
      } catch (error) {
        this.$message.error('加载任务详情失败')
        console.error(error)
        this.$router.push('/')
      } finally {
        this.loading = false
      }
    },
    goToStage() {
      if (this.task?.stage?.id) {
        this.$router.push(`/stage/${this.task.stage.id}`)
      }
    },
    getTaskStatus(task) {
      if (!task) return ''
      if (task.result_summary || task.result_description) {
        return '已完成'
      }
      return '进行中'
    },
    getTaskStatusClass(task) {
      if (!task) return ''
      if (task.result_summary || task.result_description) {
        return 'completed'
      }
      return 'in-progress'
    },
    getImageUrl(path) {
      return `http://localhost:5000/uploads/${path}`
    },
    previewImage(image) {
      this.previewImageUrl = this.getImageUrl(image.path)
      this.imagePreviewVisible = true
    }
  }
}
</script>

<style scoped>
.breadcrumb {
  margin-bottom: 20px;
}

.breadcrumb :deep(.el-breadcrumb__item:not(:last-child)) {
  cursor: pointer;
  color: rgba(255, 255, 255, 0.8);
}

.breadcrumb :deep(.el-breadcrumb__item:not(:last-child):hover) {
  color: white;
}

.task-header {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-bottom: 20px;
}

.task-code {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 8px 20px;
  border-radius: 25px;
  font-size: 1rem;
  font-weight: 600;
}

.task-status {
  padding: 6px 16px;
  border-radius: 15px;
  font-size: 0.9rem;
  font-weight: 600;
}

.task-status.completed {
  background: rgba(255, 255, 255, 0.2);
  color: #4CAF50;
  border: 1px solid rgba(76, 175, 80, 0.3);
}

.task-status.in-progress {
  background: rgba(255, 255, 255, 0.2);
  color: #FF9800;
  border: 1px solid rgba(255, 152, 0, 0.3);
}

.task-content {
  max-width: 900px;
  margin: 0 auto;
}

.info-section, .result-section {
  background: white;
  border-radius: 12px;
  padding: 30px;
  margin-bottom: 30px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.info-section h2, .result-section h2 {
  color: #2c3e50;
  font-size: 1.5rem;
  margin-bottom: 25px;
  font-weight: 600;
  border-bottom: 2px solid #667eea;
  padding-bottom: 10px;
}

.info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 25px;
}

.info-item.full-width {
  grid-column: 1 / -1;
}

.info-label {
  display: flex;
  align-items: center;
  gap: 8px;
  font-weight: 600;
  color: #667eea;
  margin-bottom: 10px;
  font-size: 0.95rem;
}

.info-value {
  color: #2c3e50;
  line-height: 1.6;
  font-size: 1rem;
}

.result-item {
  margin-bottom: 30px;
}

.result-item:last-child {
  margin-bottom: 0;
}

.result-item h3 {
  display: flex;
  align-items: center;
  gap: 10px;
  color: #2c3e50;
  font-size: 1.2rem;
  margin-bottom: 15px;
  font-weight: 600;
}

.result-content {
  background: #f8f9fa;
  padding: 20px;
  border-radius: 8px;
  line-height: 1.8;
  color: #2c3e50;
  border-left: 4px solid #667eea;
}

.image-gallery {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 15px;
  margin-top: 15px;
}

.image-item {
  cursor: pointer;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
}

.image-item:hover {
  transform: translateY(-3px);
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
}

.image-item img {
  width: 100%;
  height: 150px;
  object-fit: cover;
  display: block;
}

.no-result-section {
  background: white;
  border-radius: 12px;
  padding: 60px 30px;
  text-align: center;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.image-preview {
  text-align: center;
}

.image-preview img {
  max-width: 100%;
  max-height: 70vh;
  object-fit: contain;
  border-radius: 8px;
}

@media (max-width: 768px) {
  .task-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }
  
  .info-grid {
    grid-template-columns: 1fr;
  }
  
  .info-section, .result-section {
    padding: 20px;
  }
  
  .image-gallery {
    grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
  }
}
</style>