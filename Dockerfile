# Multi-stage Dockerfile for Keti Project

# Stage 1: Build frontend application
FROM node:16-alpine AS frontend-builder

# Set working directory
WORKDIR /app

# Copy frontend dependency files
COPY package*.json ./

# Install frontend dependencies
# Use npm mirror and increase timeout to fix network issues
RUN npm config set registry https://registry.npmmirror.com && npm ci --timeout=60000

# Copy frontend source code
COPY public/ ./public/
COPY src/ ./src/
COPY vue.config.js ./
COPY .eslintrc.js ./

# Build frontend application
RUN npm run build

# Stage 2: Build final image
FROM python:3.9-alpine

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apk add --no-cache \
    nginx \
    supervisor \
    sqlite \
    curl \
    && rm -rf /var/cache/apk/*

# Copy Python dependency file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py init_db.py init_db_simple.py test_db.py debug_app.py test_api.py .env ./

# Copy built frontend files from frontend builder stage
COPY --from=frontend-builder /app/dist /var/www/html

# Create necessary directories
RUN mkdir -p /app/uploads /app/instance /var/log/supervisor /etc/supervisor/conf.d && \
    chmod 755 /app/instance && \
    chown -R root:root /app

# Create nginx configuration file
RUN cat > /etc/nginx/nginx.conf << 'EOF'
user nginx;
worker_processes auto;
error_log /var/log/nginx/error.log warn;
pid /var/run/nginx.pid;

events {
    worker_connections 1024;
}

http {
    include /etc/nginx/mime.types;
    default_type application/octet-stream;
    
    sendfile on;
    tcp_nopush on;
    tcp_nodelay on;
    keepalive_timeout 65;
    types_hash_max_size 2048;
    
    server {
        listen 8080;
        server_name localhost;
        root /var/www/html;
        index index.html;
        
        # 前端静态文件
        location / {
            try_files $uri $uri/ /index.html;
        }
        
        # API代理到Flask后端
        location /api/ {
            proxy_pass http://127.0.0.1:5000;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }
        
        # 文件上传代理
        location /uploads/ {
            proxy_pass http://127.0.0.1:5000;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }
    }
}
EOF

# Create supervisor configuration file
RUN cat > /etc/supervisor/conf.d/supervisord.conf << 'EOF'
[supervisord]
nodaemon=true
user=root
logfile=/var/log/supervisor/supervisord.log
pidfile=/var/run/supervisord.pid

[program:nginx]
command=nginx -g "daemon off;"
autostart=true
autorestart=true
stderr_logfile=/var/log/supervisor/nginx.err.log
stdout_logfile=/var/log/supervisor/nginx.out.log
user=root

[program:flask]
command=python app.py
directory=/app
autostart=true
autorestart=true
stderr_logfile=/var/log/supervisor/flask.err.log
stdout_logfile=/var/log/supervisor/flask.out.log
environment=FLASK_ENV=production
user=root
EOF

# Skip database initialization during build
# Database will be initialized at runtime

# Fix Flask app.py for production
RUN sed -i 's/app.run(debug=True, host="0.0.0.0", port=5000)/app.run(debug=False, host="0.0.0.0", port=5000)/' app.py

# Set permissions
RUN chown -R nginx:nginx /var/www/html && \
    chmod -R 755 /var/www/html && \
    chown -R root:root /app

# Expose port
EXPOSE 8080

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8080/api/stages || exit 1

# Start supervisor and initialize database
CMD ["sh", "-c", "cd /app && python init_db_simple.py && /usr/bin/supervisord -c /etc/supervisor/conf.d/supervisord.conf"]