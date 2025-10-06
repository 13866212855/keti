<template>
  <div class="stage-detail">
    <div class="page-header">
      <div class="container">
        <div class="breadcrumb">
          <el-breadcrumb separator="/">
            <el-breadcrumb-item @click="$router.push('/')">首页</el-breadcrumb-item>
            <el-breadcrumb-item>{{ stage?.name }}</el-breadcrumb-item>
          </el-breadcrumb>
        </div>
        <h1>{{ stage?.name }}</h1>
        <div class="stage-meta">
          <span class="time-range">
            <el-icon><Calendar /></el-icon>
            {{ stage?.time_range }}
          </span>
        </div>
        <p>{{ stage?.main_goal }}</p>
      </div>
    </div>

    <div class="content-section">
      <div class="container">
        <div class="section-header">
          <h2>阶段任务列表</h2>
          <p>本阶段共包含 {{ tasks.length }} 个具体任务，点击任务卡片查看详细信息</p>
        </div>

        <div class="task-list" v-loading="loading">
          <div 
            v-for="task in tasks" 
            :key="task.id"
            class="task-item"
            @click="goToTask(task.id)"
          >
            <div class="task-header">
              <div class="task-code">{{ task.task_code }}</div>
              <div class="task-status" :class="getTaskStatusClass(task)">
                {{ getTaskStatus(task) }}
              </div>
            </div>
            
            <h3 class="task-title">{{ task.name }}</h3>
            
            <div class="task-goal">
              <strong>目标：</strong>{{ task.goal }}
            </div>
            
            <div class="task-meta">
              <span>
                <el-icon><User /></el-icon>
                负责人：{{ task.person_in_charge }}
              </span>
              <span>
                <el-icon><Clock /></el-icon>
                截止时间：{{ task.deadline }}
              </span>
            </div>
            
            <div class="task-footer">
              <el-button type="primary" size="small">
                查看详情
                <el-icon class="el-icon--right"><ArrowRight /></el-icon>
              </el-button>
            </div>
          </div>
        </div>

        <div v-if="tasks.length === 0 && !loading" class="empty-state">
          <el-empty description="暂无任务数据" />
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { publicAPI } from '@/api'
import { Calendar, User, Clock, ArrowRight } from '@element-plus/icons-vue'

export default {
  name: 'StageDetail',
  components: {
    Calendar,
    User,
    Clock,
    ArrowRight
  },
  props: {
    id: {
      type: String,
      required: true
    }
  },
  data() {
    return {
      stage: null,
      tasks: [],
      loading: false
    }
  },
  async created() {
    await this.loadData()
  },
  async beforeRouteUpdate(to, from, next) {
    if (to.params.id !== from.params.id) {
      await this.loadData()
    }
    next()
  },
  methods: {
    async loadData() {
      this.loading = true
      try {
        // 加载阶段信息
        const stages = await publicAPI.getStages()
        this.stage = stages.find(s => s.id === parseInt(this.id))
        
        if (!this.stage) {
          this.$message.error('阶段不存在')
          this.$router.push('/')
          return
        }
        
        // 加载任务列表
        this.tasks = await publicAPI.getStageTasks(this.id)
      } catch (error) {
        this.$message.error('加载数据失败')
        console.error(error)
      } finally {
        this.loading = false
      }
    },
    goToTask(taskId) {
      this.$router.push(`/task/${taskId}`)
    },
    getTaskStatus(task) {
      if (task.result_summary || task.result_description) {
        return '已完成'
      }
      return '进行中'
    },
    getTaskStatusClass(task) {
      if (task.result_summary || task.result_description) {
        return 'completed'
      }
      return 'in-progress'
    }
  }
}
</script>

<style scoped>
.breadcrumb {
  margin-bottom: 20px;
}

.breadcrumb :deep(.el-breadcrumb__item:first-child) {
  cursor: pointer;
  color: rgba(255, 255, 255, 0.8);
}

.breadcrumb :deep(.el-breadcrumb__item:first-child:hover) {
  color: white;
}

.stage-meta {
  margin: 20px 0;
}

.time-range {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: rgba(255, 255, 255, 0.2);
  padding: 8px 16px;
  border-radius: 20px;
  font-size: 0.9rem;
}

.section-header {
  text-align: center;
  margin-bottom: 40px;
}

.section-header h2 {
  font-size: 2rem;
  color: #2c3e50;
  margin-bottom: 10px;
  font-weight: 300;
}

.section-header p {
  color: #7f8c8d;
  font-size: 1.1rem;
}

.task-item {
  background: white;
  border-radius: 12px;
  padding: 25px;
  margin-bottom: 20px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  cursor: pointer;
  border: 2px solid transparent;
}

.task-item:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.12);
  border-color: #667eea;
}

.task-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.task-code {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 6px 16px;
  border-radius: 20px;
  font-size: 0.9rem;
  font-weight: 600;
}

.task-status {
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 600;
}

.task-status.completed {
  background: #d4edda;
  color: #155724;
}

.task-status.in-progress {
  background: #fff3cd;
  color: #856404;
}

.task-title {
  font-size: 1.3rem;
  color: #2c3e50;
  margin-bottom: 15px;
  font-weight: 600;
  line-height: 1.4;
}

.task-goal {
  color: #5a6c7d;
  line-height: 1.6;
  margin-bottom: 20px;
}

.task-goal strong {
  color: #2c3e50;
}

.task-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  margin-bottom: 20px;
  font-size: 0.9rem;
  color: #7f8c8d;
}

.task-meta span {
  display: flex;
  align-items: center;
  gap: 6px;
}

.task-footer {
  text-align: right;
  border-top: 1px solid #f0f0f0;
  padding-top: 15px;
}

.empty-state {
  text-align: center;
  padding: 60px 0;
}

@media (max-width: 768px) {
  .task-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 10px;
  }
  
  .task-meta {
    flex-direction: column;
    gap: 10px;
  }
  
  .task-footer {
    text-align: center;
  }
}
</style>