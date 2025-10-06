<template>
  <div class="admin-dashboard">
    <div class="dashboard-header">
      <div class="container">
        <div class="header-content">
          <div class="header-info">
            <h1>管理后台</h1>
            <p>DeepSeek课题管理系统</p>
          </div>
          <div class="header-actions">
            <el-button @click="$router.push('/')" type="info" plain>
              <el-icon><View /></el-icon>
              查看前台
            </el-button>
            <el-button @click="handleLogout" type="danger" plain>
              <el-icon><SwitchButton /></el-icon>
              退出登录
            </el-button>
          </div>
        </div>
      </div>
    </div>

    <div class="dashboard-content">
      <div class="container">
        <div class="content-header">
          <h2>任务管理</h2>
          <p>管理所有课题任务的实施过程结果</p>
        </div>

        <div class="task-table-container" v-loading="loading">
          <el-table
            :data="tasks"
            style="width: 100%"
            :row-class-name="getRowClassName"
            @row-click="handleRowClick"
          >
            <el-table-column prop="task_code" label="任务编号" width="100" sortable>
              <template #default="{ row }">
                <el-tag type="primary">{{ row.task_code }}</el-tag>
              </template>
            </el-table-column>
            
            <el-table-column prop="name" label="任务名称" min-width="200">
              <template #default="{ row }">
                <div class="task-name">{{ row.name }}</div>
              </template>
            </el-table-column>
            
            <el-table-column prop="stage_name" label="所属阶段" width="180">
              <template #default="{ row }">
                <el-tag type="info" size="small">{{ row.stage_name }}</el-tag>
              </template>
            </el-table-column>
            
            <el-table-column label="完成状态" width="120" align="center">
              <template #default="{ row }">
                <el-tag 
                  :type="getStatusType(row)" 
                  size="small"
                >
                  {{ getStatusText(row) }}
                </el-tag>
              </template>
            </el-table-column>
            
            <el-table-column label="结果概述" min-width="200">
              <template #default="{ row }">
                <div class="result-summary">
                  {{ row.result_summary || '暂无' }}
                </div>
              </template>
            </el-table-column>
            
            <el-table-column label="操作" width="120" align="center">
              <template #default="{ row }">
                <el-button
                  type="primary"
                  size="small"
                  @click.stop="editTask(row)"
                >
                  <el-icon><Edit /></el-icon>
                  编辑
                </el-button>
              </template>
            </el-table-column>
          </el-table>
        </div>

        <div v-if="tasks.length === 0 && !loading" class="empty-state">
          <el-empty description="暂无任务数据" />
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { adminAPI } from '@/api'

export default {
  name: 'AdminDashboard',
  data() {
    return {
      tasks: [],
      loading: false
    }
  },
  async created() {
    await this.loadTasks()
  },
  methods: {
    async loadTasks() {
      this.loading = true
      try {
        this.tasks = await adminAPI.getTasks()
      } catch (error) {
        this.$message.error('加载任务列表失败')
        console.error(error)
      } finally {
        this.loading = false
      }
    },
    editTask(task) {
      this.$router.push(`/admin/task/${task.id}`)
    },
    handleRowClick(row) {
      this.editTask(row)
    },
    getStatusType(task) {
      if (task.result_summary || task.result_description) {
        return 'success'
      }
      return 'warning'
    },
    getStatusText(task) {
      if (task.result_summary || task.result_description) {
        return '已完成'
      }
      return '进行中'
    },
    getRowClassName({ row }) {
      if (row.result_summary || row.result_description) {
        return 'completed-row'
      }
      return 'pending-row'
    },
    handleLogout() {
      this.$confirm('确定要退出登录吗？', '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(() => {
        localStorage.removeItem('admin_token')
        this.$message.success('已退出登录')
        this.$router.push('/admin')
      }).catch(() => {
        // 用户取消
      })
    }
  }
}
</script>

<style scoped>
.dashboard-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 30px 0;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header-info h1 {
  font-size: 2rem;
  margin-bottom: 5px;
  font-weight: 600;
}

.header-info p {
  opacity: 0.9;
  font-size: 1rem;
}

.header-actions {
  display: flex;
  gap: 10px;
}

.dashboard-content {
  padding: 40px 0;
}

.content-header {
  text-align: center;
  margin-bottom: 40px;
}

.content-header h2 {
  font-size: 1.8rem;
  color: #2c3e50;
  margin-bottom: 10px;
  font-weight: 600;
}

.content-header p {
  color: #7f8c8d;
  font-size: 1.1rem;
}

.task-table-container {
  background: white;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.task-name {
  font-weight: 500;
  color: #2c3e50;
  line-height: 1.4;
}

.result-summary {
  color: #7f8c8d;
  font-size: 0.9rem;
  line-height: 1.4;
  max-width: 200px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.empty-state {
  text-align: center;
  padding: 60px 0;
}

/* 表格行样式 */
:deep(.el-table .completed-row) {
  background-color: #f0f9ff;
}

:deep(.el-table .completed-row:hover > td) {
  background-color: #e0f2fe !important;
}

:deep(.el-table .pending-row) {
  background-color: #fffbf0;
}

:deep(.el-table .pending-row:hover > td) {
  background-color: #fef3e2 !important;
}

:deep(.el-table tbody tr) {
  cursor: pointer;
}

:deep(.el-table .el-table__cell) {
  padding: 15px 0;
}

@media (max-width: 768px) {
  .header-content {
    flex-direction: column;
    gap: 20px;
    text-align: center;
  }
  
  .header-actions {
    justify-content: center;
  }
  
  .task-table-container {
    padding: 15px;
    overflow-x: auto;
  }
  
  .content-header h2 {
    font-size: 1.5rem;
  }
}
</style>