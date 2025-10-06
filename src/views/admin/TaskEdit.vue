<template>
  <div class="task-edit">
    <div class="page-header">
      <div class="container">
        <div class="breadcrumb">
          <el-breadcrumb separator="/">
            <el-breadcrumb-item @click="$router.push('/admin/dashboard')">管理后台</el-breadcrumb-item>
            <el-breadcrumb-item>编辑任务</el-breadcrumb-item>
          </el-breadcrumb>
        </div>
        <h1>编辑任务结果</h1>
        <p v-if="task">{{ task.task_code }} - {{ task.name }}</p>
      </div>
    </div>

    <div class="content-section" v-loading="loading">
      <div class="container">
        <div class="edit-content">
          <!-- 任务基本信息 -->
          <div class="info-section">
            <h2>任务基本信息</h2>
            <div class="task-info" v-if="task">
              <div class="info-row">
                <span class="label">任务编号：</span>
                <span class="value">{{ task.task_code }}</span>
              </div>
              <div class="info-row">
                <span class="label">任务名称：</span>
                <span class="value">{{ task.name }}</span>
              </div>
              <div class="info-row">
                <span class="label">所属阶段：</span>
                <span class="value">{{ task.stage?.name }}</span>
              </div>
              <div class="info-row">
                <span class="label">负责人：</span>
                <span class="value">{{ task.person_in_charge }}</span>
              </div>
              <div class="info-row">
                <span class="label">完成时限：</span>
                <span class="value">{{ task.deadline }}</span>
              </div>
            </div>
          </div>

          <!-- 编辑表单 -->
          <div class="edit-section">
            <h2>实施过程结果</h2>
            <el-form
              ref="editForm"
              :model="editForm"
              label-width="120px"
              class="edit-form"
            >
              <el-form-item label="总结概述">
                <el-input
                  v-model="editForm.result_summary"
                  type="textarea"
                  :rows="4"
                  placeholder="请输入任务实施的总结概述..."
                  maxlength="500"
                  show-word-limit
                />
              </el-form-item>
              
              <el-form-item label="场景描述">
                <el-input
                  v-model="editForm.result_description"
                  type="textarea"
                  :rows="6"
                  placeholder="请详细描述任务实施的具体场景和过程..."
                  maxlength="2000"
                  show-word-limit
                />
              </el-form-item>
              
              <el-form-item label="相关图片">
                <div class="image-upload-section">
                  <!-- 图片上传 -->
                  <el-upload
                    ref="upload"
                    :action="uploadUrl"
                    :headers="uploadHeaders"
                    :on-success="handleUploadSuccess"
                    :on-error="handleUploadError"
                    :before-upload="beforeUpload"
                    :show-file-list="false"
                    accept="image/*"
                    class="image-uploader"
                  >
                    <el-button type="primary" :loading="uploading">
                      <el-icon><Plus /></el-icon>
                      {{ uploading ? '上传中...' : '上传图片' }}
                    </el-button>
                  </el-upload>
                  
                  <!-- 图片列表 -->
                  <div v-if="images.length > 0" class="image-list">
                    <div 
                      v-for="image in images" 
                      :key="image.id"
                      class="image-item"
                    >
                      <img :src="getImageUrl(image.path)" :alt="task?.name" />
                      <div class="image-overlay">
                        <el-button
                          type="danger"
                          size="small"
                          circle
                          @click="deleteImage(image)"
                          :loading="image.deleting"
                        >
                          <el-icon><Delete /></el-icon>
                        </el-button>
                      </div>
                    </div>
                  </div>
                  
                  <div v-else class="no-images">
                    <el-empty description="暂无图片" :image-size="80" />
                  </div>
                </div>
              </el-form-item>
              
              <el-form-item>
                <div class="form-actions">
                  <el-button @click="$router.go(-1)">取消</el-button>
                  <el-button type="primary" @click="saveTask" :loading="saving">
                    {{ saving ? '保存中...' : '保存' }}
                  </el-button>
                </div>
              </el-form-item>
            </el-form>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { publicAPI, adminAPI } from '@/api'
import { Plus, Delete } from '@element-plus/icons-vue'

export default {
  name: 'TaskEdit',
  components: {
    Plus,
    Delete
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
      editForm: {
        result_summary: '',
        result_description: ''
      },
      images: [],
      loading: false,
      saving: false,
      uploading: false
    }
  },
  computed: {
    uploadUrl() {
      return `http://localhost:5000/api/admin/tasks/${this.id}/images`
    },
    uploadHeaders() {
      const token = localStorage.getItem('admin_token')
      return {
        Authorization: `Bearer ${token}`
      }
    }
  },
  async created() {
    await this.loadTask()
  },
  methods: {
    async loadTask() {
      this.loading = true
      try {
        this.task = await publicAPI.getTask(this.id)
        
        // 填充表单数据
        this.editForm.result_summary = this.task.result_summary || ''
        this.editForm.result_description = this.task.result_description || ''
        this.images = this.task.images || []
        
      } catch (error) {
        this.$message.error('加载任务详情失败')
        console.error(error)
        this.$router.push('/admin/dashboard')
      } finally {
        this.loading = false
      }
    },
    async saveTask() {
      this.saving = true
      try {
        await adminAPI.updateTask(this.id, this.editForm)
        this.$message.success('保存成功')
        this.$router.push('/admin/dashboard')
      } catch (error) {
        this.$message.error('保存失败')
        console.error(error)
      } finally {
        this.saving = false
      }
    },
    beforeUpload(file) {
      const isImage = file.type.startsWith('image/')
      const isLt5M = file.size / 1024 / 1024 < 5

      if (!isImage) {
        this.$message.error('只能上传图片文件!')
        return false
      }
      if (!isLt5M) {
        this.$message.error('图片大小不能超过 5MB!')
        return false
      }
      
      this.uploading = true
      return true
    },
    handleUploadSuccess(response) {
      this.uploading = false
      this.$message.success('图片上传成功')
      this.images.push(response.image)
    },
    handleUploadError(error) {
      this.uploading = false
      console.error('上传失败:', error)
      this.$message.error('图片上传失败')
    },
    async deleteImage(image) {
      try {
        this.$set(image, 'deleting', true)
        
        await this.$confirm('确定要删除这张图片吗？', '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'warning'
        })
        
        await adminAPI.deleteImage(image.id)
        
        // 从列表中移除
        const index = this.images.findIndex(img => img.id === image.id)
        if (index > -1) {
          this.images.splice(index, 1)
        }
        
        this.$message.success('图片删除成功')
        
      } catch (error) {
        if (error !== 'cancel') {
          console.error('删除失败:', error)
          this.$message.error('图片删除失败')
        }
      } finally {
        this.$set(image, 'deleting', false)
      }
    },
    getImageUrl(path) {
      return `http://localhost:5000/uploads/${path}`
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

.edit-content {
  max-width: 900px;
  margin: 0 auto;
}

.info-section, .edit-section {
  background: white;
  border-radius: 12px;
  padding: 30px;
  margin-bottom: 30px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
}

.info-section h2, .edit-section h2 {
  color: #2c3e50;
  font-size: 1.5rem;
  margin-bottom: 25px;
  font-weight: 600;
  border-bottom: 2px solid #667eea;
  padding-bottom: 10px;
}

.task-info {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 15px;
}

.info-row {
  display: flex;
  align-items: center;
  padding: 10px 0;
}

.info-row .label {
  font-weight: 600;
  color: #667eea;
  min-width: 100px;
}

.info-row .value {
  color: #2c3e50;
  flex: 1;
}

.edit-form {
  margin-top: 20px;
}

.image-upload-section {
  border: 2px dashed #d9d9d9;
  border-radius: 8px;
  padding: 20px;
  text-align: center;
  background: #fafafa;
}

.image-uploader {
  margin-bottom: 20px;
}

.image-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
  gap: 15px;
  margin-top: 20px;
}

.image-item {
  position: relative;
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
  height: 120px;
  object-fit: cover;
  display: block;
}

.image-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.image-item:hover .image-overlay {
  opacity: 1;
}

.no-images {
  padding: 40px 0;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 30px;
  padding-top: 20px;
  border-top: 1px solid #f0f0f0;
}

@media (max-width: 768px) {
  .info-section, .edit-section {
    padding: 20px;
  }
  
  .task-info {
    grid-template-columns: 1fr;
  }
  
  .info-row {
    flex-direction: column;
    align-items: flex-start;
    gap: 5px;
  }
  
  .image-list {
    grid-template-columns: repeat(auto-fill, minmax(120px, 1fr));
  }
  
  .form-actions {
    justify-content: center;
  }
}
</style>