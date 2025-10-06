<template>
  <div class="home">
    <div class="page-header">
      <div class="container">
        <h1>"DeepSeek"赋能农村中学课堂教学的路径研究</h1>
        <p>探索人工智能与教育教学深度融合的创新实践</p>
      </div>
    </div>

    <div class="content-section">
      <div class="container">
        <div class="intro-section">
          <h2>课题实施阶段</h2>
          <p>本课题分为三个主要实施阶段，每个阶段都有明确的目标和具体的实施任务。点击下方阶段卡片查看详细内容。</p>
        </div>

        <div class="card-grid" v-loading="loading">
          <div 
            v-for="stage in stages" 
            :key="stage.id"
            class="stage-card"
            @click="goToStage(stage.id)"
          >
            <div class="stage-number">{{ getStageNumber(stage.name) }}</div>
            <h3>{{ stage.name }}</h3>
            <div class="time-range">
              <el-icon><Calendar /></el-icon>
              {{ stage.time_range }}
            </div>
            <div class="description">{{ stage.main_goal }}</div>
            <div class="card-footer">
              <el-button type="primary" size="small">
                查看详情
                <el-icon class="el-icon--right"><ArrowRight /></el-icon>
              </el-button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="footer-section">
      <div class="container">
        <div class="footer-content">
          <div class="footer-info">
            <h3>课题信息</h3>
            <p>本课题旨在探索DeepSeek等AI工具在农村中学课堂教学中的应用路径，通过跨学科案例开发与实践，形成可推广的教学模式。</p>
          </div>
          <div class="footer-stats">
            <div class="stat-item">
              <div class="stat-number">{{ stages.length }}</div>
              <div class="stat-label">实施阶段</div>
            </div>
            <div class="stat-item">
              <div class="stat-number">{{ totalTasks }}</div>
              <div class="stat-label">具体任务</div>
            </div>
            <div class="stat-item">
              <div class="stat-number">12</div>
              <div class="stat-label">参与成员</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { publicAPI } from '@/api'
import { Calendar, ArrowRight } from '@element-plus/icons-vue'

export default {
  name: 'Home',
  components: {
    Calendar,
    ArrowRight
  },
  data() {
    return {
      stages: [],
      loading: false,
      totalTasks: 0
    }
  },
  async created() {
    await this.loadStages()
  },
  methods: {
    async loadStages() {
      this.loading = true
      try {
        this.stages = await publicAPI.getStages()
        // 计算总任务数
        for (const stage of this.stages) {
          const tasks = await publicAPI.getStageTasks(stage.id)
          this.totalTasks += tasks.length
        }
      } catch (error) {
        this.$message.error('加载数据失败')
        console.error(error)
      } finally {
        this.loading = false
      }
    },
    goToStage(stageId) {
      this.$router.push(`/stage/${stageId}`)
    },
    getStageNumber(stageName) {
      if (stageName.includes('阶段一')) return '01'
      if (stageName.includes('阶段二')) return '02'
      if (stageName.includes('阶段三')) return '03'
      return '00'
    }
  }
}
</script>

<style scoped>
.intro-section {
  text-align: center;
  margin-bottom: 40px;
}

.intro-section h2 {
  font-size: 2rem;
  color: #2c3e50;
  margin-bottom: 15px;
  font-weight: 300;
}

.intro-section p {
  font-size: 1.1rem;
  color: #7f8c8d;
  max-width: 600px;
  margin: 0 auto;
  line-height: 1.6;
}

.stage-number {
  display: inline-block;
  width: 50px;
  height: 50px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  font-weight: bold;
  margin-bottom: 20px;
}

.card-footer {
  margin-top: 20px;
  text-align: right;
}

.footer-section {
  background: #2c3e50;
  color: white;
  padding: 60px 0;
  margin-top: 60px;
}

.footer-content {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 40px;
  align-items: center;
}

.footer-info h3 {
  font-size: 1.5rem;
  margin-bottom: 15px;
  color: #ecf0f1;
}

.footer-info p {
  line-height: 1.8;
  color: #bdc3c7;
}

.footer-stats {
  display: flex;
  justify-content: space-around;
  text-align: center;
}

.stat-item {
  padding: 20px;
}

.stat-number {
  font-size: 2.5rem;
  font-weight: bold;
  color: #667eea;
  margin-bottom: 5px;
}

.stat-label {
  font-size: 0.9rem;
  color: #bdc3c7;
  text-transform: uppercase;
  letter-spacing: 1px;
}

@media (max-width: 768px) {
  .footer-content {
    grid-template-columns: 1fr;
    text-align: center;
  }
  
  .footer-stats {
    margin-top: 30px;
  }
  
  .stat-item {
    padding: 10px;
  }
}
</style>