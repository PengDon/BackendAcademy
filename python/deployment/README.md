# Python部署知识点

## 核心概念速查

### 1. Python应用部署概述
- **定义**：将开发完成的Python应用程序发布到生产环境，使其可供用户访问的过程
- **核心要素**：
  - 应用打包
  - 环境配置
  - 服务器部署
  - 监控和维护
- **部署方式**：
  - 传统服务器部署
  - 容器化部署（Docker）
  - 云平台部署（Heroku, AWS, GCP, Azure）
  - 无服务器部署（Serverless）

### 2. 部署环境类型
- **开发环境**：用于开发和测试的本地环境
- **测试环境**：用于自动化测试和QA的环境
- **预生产环境**：与生产环境尽可能相似的环境
- **生产环境**：面向真实用户的环境

### 3. Python部署工具和平台
- **WSGI服务器**：Gunicorn, uWSGI
- **ASGI服务器**：Uvicorn, Daphne
- **容器化**：Docker, Podman
- **编排工具**：Kubernetes, Docker Compose
- **云平台**：Heroku, AWS Elastic Beanstalk, Google App Engine
- **配置管理**：Environment Variables, Config Files, Vault

### 4. 应用打包和依赖管理

#### 虚拟环境管理
```bash
# 使用venv创建虚拟环境
python -m venv myenv
source myenv/bin/activate  # Linux/Mac
# myenv\Scripts\activate  # Windows

# 使用virtualenv
pip install virtualenv
virtualenv myenv
source myenv/bin/activate

# 使用conda
conda create -n myenv python=3.9
conda activate myenv
```

#### 依赖管理
```python
# requirements.txt示例
Flask==2.0.1
SQLAlchemy==1.4.22
psycopg2-binary==2.9.1
gunicorn==20.1.0
redis==3.5.3

# 使用pip-tools管理依赖
# requirements.in
Flask
SQLAlchemy
psycopg2-binary
gunicorn
redis

# 编译精确依赖
pip-compile requirements.in

# 安装依赖
pip-sync requirements.txt
```

#### 应用打包
```python
# setup.py示例
from setuptools import setup, find_packages

setup(
    name="myapp",
    version="1.0.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "Flask>=2.0.0",
        "SQLAlchemy>=1.4.0",
        "psycopg2-binary>=2.9.0",
    ],
    entry_points={
        "console_scripts": [
            "myapp=myapp.cli:main",
        ],
    },
)

# pyproject.toml示例 (现代Python打包方式)
"""
[build-system]
requires = ["setuptools>=45", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "myapp"
version = "1.0.0"
dependencies = [
    "Flask>=2.0.0",
    "SQLAlchemy>=1.4.0",
    "psycopg2-binary>=2.9.0",
]

[project.scripts]
myapp = "myapp.cli:main"
"""
```

## 常见面试问题

### 1. WSGI和ASGI有什么区别？
答：WSGI和ASGI是Python Web服务器和应用之间的接口标准：

```python
# WSGI应用示例 (同步)
def wsgi_app(environ, start_response):
    """WSGI应用必须是同步的"""
    status = '200 OK'
    headers = [('Content-type', 'text/plain')]
    start_response(status, headers)
    return [b'Hello, WSGI World!']

# Flask应用 (WSGI)
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello, Flask!'

# 运行WSGI应用
# gunicorn myapp:wsgi_app
# uwsgi --http :8000 --wsgi-file myapp.py --callable wsgi_app

# ASGI应用示例 (异步)
async def asgi_app(scope, receive, send):
    """ASGI应用支持异步"""
    assert scope['type'] == 'http'
    
    await send({
        'type': 'http.response.start',
        'status': 200,
        'headers': [
            [b'content-type', b'text/plain'],
        ],
    })
    await send({
        'type': 'http.response.body',
        'body': b'Hello, ASGI World!',
    })

# FastAPI应用 (ASGI)
from fastapi import FastAPI
import asyncio

app = FastAPI()

@app.get('/')
async def hello():
    # 可以执行异步操作
    await asyncio.sleep(0.1)
    return {'message': 'Hello, FastAPI!'}

# 运行ASGI应用
# uvicorn myapp:asgi_app --host 0.0.0.0 --port 8000
# uvicorn main:app --reload

# 主要区别：
"""
1. 同步vs异步：
   - WSGI：同步接口，每个请求阻塞处理
   - ASGI：异步接口，支持异步处理

2. 协议支持：
   - WSGI：仅支持HTTP
   - ASGI：支持HTTP、WebSocket、HTTP/2等

3. 服务器：
   - WSGI：Gunicorn, uWSGI
   - ASGI：Uvicorn, Daphne, Hypercorn

4. 应用框架：
   - WSGI：Flask, Django
   - ASGI：FastAPI, Starlette, Quart
"""
```

### 2. Docker容器化部署的优势和步骤？
答：Docker容器化部署提供了环境一致性、可移植性和易于扩展等优势：

```dockerfile
# Dockerfile示例
# 使用官方Python运行时作为基础镜像
FROM python:3.9-slim

# 设置工作目录
WORKDIR /app

# 设置环境变量
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# 安装系统依赖
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 创建非root用户
RUN adduser --disabled-password --gecos '' appuser
RUN chown -R appuser:appuser /app
USER appuser

# 暴露端口
EXPOSE 8000

# 运行应用
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "4", "myapp:app"]

# 多阶段构建示例（减小镜像大小）
# 构建阶段
FROM python:3.9 as builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

# 运行阶段
FROM python:3.9-slim

WORKDIR /app

# 从构建阶段复制依赖
COPY --from=builder /root/.local /root/.local

# 确保pip包在PATH中
ENV PATH=/root/.local/bin:$PATH

COPY . .

EXPOSE 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "4", "myapp:app"]
```

```yaml
# docker-compose.yml示例
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/myapp
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - db
      - redis
    volumes:
      - ./logs:/app/logs
    restart: unless-stopped

  db:
    image: postgres:13
    environment:
      - POSTGRES_DB=myapp
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init.sql:/docker-entrypoint-initdb.d/init.sql
    restart: unless-stopped

  redis:
    image: redis:6-alpine
    restart: unless-stopped

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - web
    restart: unless-stopped

volumes:
  postgres_data:

# 使用命令
# 构建和启动
# docker-compose up --build

# 后台运行
# docker-compose up -d

# 查看日志
# docker-compose logs -f web

# 扩展服务
# docker-compose up -d --scale web=3
```

### 3. 如何实现零停机部署？
答：零停机部署（Blue-Green Deployment）确保在部署新版本时不中断服务：

```python
# 健康检查端点
from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/health')
def health_check():
    """基础健康检查"""
    return jsonify({
        'status': 'healthy',
        'version': os.getenv('APP_VERSION', '1.0.0')
    })

@app.route('/health/detailed')
def detailed_health_check():
    """详细健康检查"""
    checks = {
        'database': check_database(),
        'redis': check_redis(),
        'external_api': check_external_api()
    }
    
    overall_status = 'healthy' if all(checks.values()) else 'unhealthy'
    
    return jsonify({
        'status': overall_status,
        'checks': checks,
        'version': os.getenv('APP_VERSION', '1.0.0')
    })

def check_database():
    """检查数据库连接"""
    try:
        # 实际的数据库检查逻辑
        return True
    except:
        return False

def check_redis():
    """检查Redis连接"""
    try:
        # 实际的Redis检查逻辑
        return True
    except:
        return False

def check_external_api():
    """检查外部API"""
    try:
        # 实际的外部API检查逻辑
        return True
    except:
        return False

# 信号处理实现优雅关闭
import signal
import sys
import time

class GracefulKiller:
    def __init__(self):
        self.kill_now = False
        signal.signal(signal.SIGINT, self._exit_gracefully)
        signal.signal(signal.SIGTERM, self._exit_gracefully)

    def _exit_gracefully(self, signum, frame):
        print(f"Received signal {signum}, shutting down gracefully...")
        self.kill_now = True

# 在应用中使用
killer = GracefulKiller()

@app.route('/long-process')
def long_process():
    """长时间运行的任务"""
    for i in range(100):
        if killer.kill_now:
            print("Process interrupted, cleaning up...")
            # 执行清理操作
            return "Process interrupted", 503
        time.sleep(1)  # 模拟工作
    return "Process completed"
```

```bash
# Blue-Green部署脚本示例
#!/bin/bash

# blue-green-deploy.sh
set -e

BLUE_PORT=8000
GREEN_PORT=8001
NGINX_CONFIG="/etc/nginx/sites-available/myapp"

# 检查当前活动的服务
CURRENT_ACTIVE=$(curl -s http://localhost:$BLUE_PORT/health | jq -r '.status' 2>/dev/null || echo "inactive")

if [ "$CURRENT_ACTIVE" = "healthy" ]; then
    # 当前蓝色环境正在运行，部署到绿色环境
    echo "Deploying to green environment..."
    DEPLOY_PORT=$GREEN_PORT
    ACTIVE_PORT=$BLUE_PORT
else
    # 当前绿色环境正在运行，部署到蓝色环境
    echo "Deploying to blue environment..."
    DEPLOY_PORT=$BLUE_PORT
    ACTIVE_PORT=$GREEN_PORT
fi

# 启动新版本
echo "Starting new version on port $DEPLOY_PORT..."
# 这里可以是启动Docker容器、运行应用等命令
# docker run -d -p $DEPLOY_PORT:8000 myapp:new-version

# 等待新服务启动并健康检查
echo "Waiting for service to be healthy..."
while ! curl -sf http://localhost:$DEPLOY_PORT/health; do
    sleep 1
done

# 更新Nginx配置
echo "Updating Nginx configuration..."
cat > $NGINX_CONFIG << EOF
upstream backend {
    server localhost:$DEPLOY_PORT;
}

server {
    listen 80;
    server_name myapp.com;
    
    location / {
        proxy_pass http://backend;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
    }
}
EOF

# 重新加载Nginx
echo "Reloading Nginx..."
nginx -s reload

# 等待确认流量切换
sleep 5

# 关闭旧服务
echo "Shutting down old service on port $ACTIVE_PORT..."
# 这里可以是停止Docker容器、杀死进程等命令
# docker stop myapp-old-version

echo "Deployment completed successfully!"
```

### 4. 如何监控和日志管理？
答：有效的监控和日志管理对于生产环境至关重要：

```python
# 结构化日志记录
import logging
import json
from datetime import datetime
import traceback

class JSONFormatter(logging.Formatter):
    """JSON格式的日志格式化器"""
    
    def format(self, record):
        log_entry = {
            'timestamp': datetime.utcnow().isoformat(),
            'level': record.levelname,
            'logger': record.name,
            'message': record.getMessage(),
            'module': record.module,
            'function': record.funcName,
            'line': record.lineno,
        }
        
        # 添加异常信息
        if record.exc_info:
            log_entry['exception'] = self.formatException(record.exc_info)
        
        # 添加额外字段
        if hasattr(record, '_extra'):
            log_entry.update(record._extra)
        
        return json.dumps(log_entry)

# 配置日志
def setup_logging():
    """设置日志配置"""
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    
    # 创建处理器
    handler = logging.StreamHandler()
    handler.setFormatter(JSONFormatter())
    
    # 添加处理器
    logger.addHandler(handler)
    
    return logger

logger = setup_logging()

# 使用示例
def process_user_request(user_id, action):
    """处理用户请求"""
    extra_fields = {
        'user_id': user_id,
        'action': action,
        'request_id': 'req-12345'
    }
    
    logger.info(f"Processing {action} for user {user_id}", extra={'_extra': extra_fields})
    
    try:
        # 模拟业务逻辑
        if action == "invalid":
            raise ValueError("Invalid action")
        
        logger.info(f"Successfully processed {action} for user {user_id}", extra={'_extra': extra_fields})
        return {"status": "success"}
        
    except Exception as e:
        logger.error(f"Failed to process {action} for user {user_id}: {str(e)}", 
                    extra={'_extra': extra_fields}, exc_info=True)
        return {"status": "error", "message": str(e)}

# 应用性能监控
import time
from functools import wraps
from prometheus_client import Counter, Histogram, Gauge

# 定义指标
REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP Requests', ['method', 'endpoint', 'status'])
REQUEST_DURATION = Histogram('http_request_duration_seconds', 'HTTP request duration', ['method', 'endpoint'])
ACTIVE_REQUESTS = Gauge('active_requests', 'Number of active requests')

def monitor_request(method, endpoint):
    """请求监控装饰器"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.time()
            ACTIVE_REQUESTS.inc()
            
            try:
                result = func(*args, **kwargs)
                status = getattr(result, 'status_code', 200)
                return result
            except Exception as e:
                status = 500
                raise
            finally:
                duration = time.time() - start_time
                ACTIVE_REQUESTS.dec()
                REQUEST_COUNT.labels(method=method, endpoint=endpoint, status=status).inc()
                REQUEST_DURATION.labels(method=method, endpoint=endpoint).observe(duration)
        return wrapper
    return decorator

# 使用示例
@monitor_request('GET', '/api/users')
def get_users():
    """获取用户列表"""
    time.sleep(0.1)  # 模拟处理时间
    return {"users": []}
```

```yaml
# Prometheus配置示例 prometheus.yml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'python-app'
    static_configs:
      - targets: ['localhost:8000']
```

```python
# 集成Prometheus指标端点
from flask import Flask, jsonify
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

@app.route('/metrics')
def metrics():
    """Prometheus指标端点"""
    resp = generate_latest()
    return resp, 200, {'Content-Type': CONTENT_TYPE_LATEST}

# 错误跟踪集成 (Sentry示例)
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration

sentry_sdk.init(
    dsn="YOUR_SENTRY_DSN",
    integrations=[FlaskIntegration()],
    traces_sample_rate=1.0
)

@app.errorhandler(Exception)
def handle_exception(e):
    """全局异常处理"""
    sentry_sdk.capture_exception(e)
    return jsonify({"error": "Internal server error"}), 500
```

### 5. 如何处理配置和密钥管理？
答：安全的配置和密钥管理是生产部署的关键：

```python
# 配置管理
import os
import yaml
from typing import Optional, Any

class Config:
    """配置管理类"""
    
    def __init__(self, config_file: Optional[str] = None):
        self.config_file = config_file
        self._config = {}
        self._load_config()
    
    def _load_config(self):
        """加载配置"""
        # 1. 从环境变量加载 (最高优先级)
        self._load_from_env()
        
        # 2. 从配置文件加载
        if self.config_file and os.path.exists(self.config_file):
            self._load_from_file()
        
        # 3. 设置默认值
        self._set_defaults()
    
    def _load_from_env(self):
        """从环境变量加载配置"""
        self._config.update({
            'DATABASE_URL': os.getenv('DATABASE_URL'),
            'REDIS_URL': os.getenv('REDIS_URL'),
            'SECRET_KEY': os.getenv('SECRET_KEY'),
            'DEBUG': os.getenv('DEBUG', 'False').lower() == 'true',
            'LOG_LEVEL': os.getenv('LOG_LEVEL', 'INFO'),
        })
    
    def _load_from_file(self):
        """从YAML文件加载配置"""
        with open(self.config_file, 'r') as f:
            file_config = yaml.safe_load(f)
            self._config.update(file_config or {})
    
    def _set_defaults(self):
        """设置默认配置"""
        defaults = {
            'HOST': '0.0.0.0',
            'PORT': 8000,
            'WORKERS': 4,
            'TIMEOUT': 30,
        }
        
        for key, value in defaults.items():
            if key not in self._config or self._config[key] is None:
                self._config[key] = value
    
    def get(self, key: str, default: Any = None) -> Any:
        """获取配置值"""
        return self._config.get(key, default)
    
    def require(self, key: str) -> Any:
        """获取必需的配置值"""
        value = self._config.get(key)
        if value is None:
            raise ValueError(f"Required configuration '{key}' is missing")
        return value

# 使用示例
config = Config('config.yaml')

DATABASE_URL = config.require('DATABASE_URL')
SECRET_KEY = config.require('SECRET_KEY')
DEBUG = config.get('DEBUG', False)

# 密钥管理 (HashiCorp Vault集成示例)
import hvac

class VaultClient:
    """Vault客户端"""
    
    def __init__(self, url: str, token: str):
        self.client = hvac.Client(url=url, token=token)
    
    def get_secret(self, path: str) -> dict:
        """获取密钥"""
        try:
            secret = self.client.secrets.kv.v2.read_secret_version(path=path)
            return secret['data']['data']
        except Exception as e:
            raise Exception(f"Failed to retrieve secret from Vault: {str(e)}")

# AWS Secrets Manager示例
import boto3
import json

class AWSSecretsManager:
    """AWS Secrets Manager客户端"""
    
    def __init__(self, region_name: str = 'us-east-1'):
        self.client = boto3.client('secretsmanager', region_name=region_name)
    
    def get_secret(self, secret_name: str) -> dict:
        """获取密钥"""
        try:
            response = self.client.get_secret_value(SecretId=secret_name)
            return json.loads(response['SecretString'])
        except Exception as e:
            raise Exception(f"Failed to retrieve secret from AWS Secrets Manager: {str(e)}")

# 环境变量加密示例
from cryptography.fernet import Fernet
import base64

class EncryptedConfig:
    """加密配置管理"""
    
    def __init__(self, encryption_key: str):
        self.cipher = Fernet(encryption_key.encode())
    
    def encrypt(self, value: str) -> str:
        """加密值"""
        return base64.b64encode(self.cipher.encrypt(value.encode())).decode()
    
    def decrypt(self, encrypted_value: str) -> str:
        """解密值"""
        return self.cipher.decrypt(base64.b64decode(encrypted_value.encode())).decode()

# 使用示例
# ENCRYPTION_KEY = os.getenv('ENCRYPTION_KEY')
# encrypted_config = EncryptedConfig(ENCRYPTION_KEY)
# decrypted_password = encrypted_config.decrypt(os.getenv('ENCRYPTED_PASSWORD'))
```

```yaml
# config.yaml示例
# 应用配置
app:
  name: "My Python App"
  version: "1.0.0"
  debug: false

# 服务器配置
server:
  host: "0.0.0.0"
  port: 8000
  workers: 4

# 数据库配置
database:
  url: "${DATABASE_URL}"  # 从环境变量获取
  pool_size: 10
  max_overflow: 20

# Redis配置
redis:
  url: "${REDIS_URL}"  # 从环境变量获取
  db: 0

# 日志配置
logging:
  level: "INFO"
  format: "json"
  file: "/var/log/myapp/app.log"
```

## 最佳实践

### 1. 部署流程最佳实践
```bash
# CI/CD流水线示例 (.github/workflows/deploy.yml)
name: Deploy

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install -r requirements-dev.txt
    
    - name: Run tests
      run: |
        pytest --cov=myapp --cov-report=xml
    
    - name: Upload coverage
      uses: codecov/codecov-action@v1

  build-and-deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Docker Buildx
      uses: docker/setup-buildx-action@v1
    
    - name: Login to DockerHub
      uses: docker/login-action@v1
      with:
        username: ${{ secrets.DOCKER_USERNAME }}
        password: ${{ secrets.DOCKER_PASSWORD }}
    
    - name: Build and push
      uses: docker/build-push-action@v2
      with:
        context: .
        push: true
        tags: myapp/myapp:latest,myapp/myapp:${{ github.sha }}
    
    - name: Deploy to production
      run: |
        ssh deploy@server 'cd /opt/myapp && docker-compose pull && docker-compose up -d'
```

```python
# 部署前检查清单
class DeploymentChecklist:
    """部署前检查清单"""
    
    def __init__(self):
        self.checks = [
            self._check_tests_pass,
            self._check_code_quality,
            self._check_security_scan,
            self._check_dependencies,
            self._check_config_files,
            self._check_database_migrations,
        ]
    
    def run_all_checks(self):
        """运行所有检查"""
        results = []
        for check in self.checks:
            try:
                result = check()
                results.append((check.__name__, result, None))
            except Exception as e:
                results.append((check.__name__, False, str(e)))
        
        return results
    
    def _check_tests_pass(self):
        """检查测试是否通过"""
        # 实际实现会运行测试套件
        return True
    
    def _check_code_quality(self):
        """检查代码质量"""
        # 检查flake8, black等
        return True
    
    def _check_security_scan(self):
        """检查安全扫描"""
        # 运行bandit等安全工具
        return True
    
    def _check_dependencies(self):
        """检查依赖"""
        # 检查requirements.txt等
        return True
    
    def _check_config_files(self):
        """检查配置文件"""
        # 检查必要的配置文件是否存在
        return True
    
    def _check_database_migrations(self):
        """检查数据库迁移"""
        # 检查是否有未应用的迁移
        return True

# 使用示例
checklist = DeploymentChecklist()
results = checklist.run_all_checks()

for check_name, passed, error in results:
    status = "PASS" if passed else "FAIL"
    print(f"{status}: {check_name}")
    if error:
        print(f"  Error: {error}")
```

### 2. 容器化最佳实践
```dockerfile
# 生产级Dockerfile示例
# 多阶段构建
FROM python:3.9-slim as builder

# 安装构建依赖
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# 设置工作目录
WORKDIR /app

# 复制并安装Python依赖
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# 运行阶段
FROM python:3.9-slim

# 创建非root用户
RUN addgroup --system appgroup &&\
    adduser --system --group appgroup appuser

# 安装运行时依赖
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# 设置工作目录
WORKDIR /app

# 从构建阶段复制依赖
COPY --from=builder /root/.local /root/.local

# 确保pip包在PATH中
ENV PATH=/root/.local/bin:$PATH

# 复制应用代码
COPY --chown=appuser:appgroup . .

# 创建日志目录
RUN mkdir -p /var/log/myapp &&\
    chown -R appuser:appgroup /var/log/myapp

# 切换到非root用户
USER appuser

# 健康检查
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# 暴露端口
EXPOSE 8000

# 设置环境变量
ENV PYTHONPATH=/app
ENV LOG_LEVEL=INFO

# 启动命令
ENTRYPOINT ["gunicorn"]
CMD ["--bind", "0.0.0.0:8000", "--workers", "4", "--timeout", "30", "myapp:app"]
```

```yaml
# 生产级docker-compose.yml
version: '3.8'

services:
  web:
    build: .
    image: myapp/myapp:${TAG:-latest}
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - REDIS_URL=${REDIS_URL}
      - SECRET_KEY=${SECRET_KEY}
      - LOG_LEVEL=${LOG_LEVEL:-INFO}
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_started
    volumes:
      - app_logs:/var/log/myapp
      - ./static:/app/static  # 静态文件挂载
    restart: unless-stopped
    deploy:
      replicas: 3
      resources:
        limits:
          memory: 512M
        reservations:
          memory: 256M
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

  db:
    image: postgres:13
    environment:
      - POSTGRES_DB=${POSTGRES_DB:-myapp}
      - POSTGRES_USER=${POSTGRES_USER:-postgres}
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init.sql:/docker-entrypoint-initdb.d/init.sql
    restart: unless-stopped
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:6-alpine
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 3s
      retries: 3

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
      - ./static:/static  # 静态文件服务
    depends_on:
      - web
    restart: unless-stopped

volumes:
  postgres_data:
  app_logs:

# 环境变量文件 (.env)
"""
DATABASE_URL=postgresql://postgres:secretpassword@db:5432/myapp
REDIS_URL=redis://redis:6379/0
SECRET_KEY=supersecretkey
POSTGRES_PASSWORD=secretpassword
LOG_LEVEL=INFO
"""
```

### 3. 监控和告警最佳实践
```python
# 综合监控解决方案
import psutil
import time
from prometheus_client import Counter, Histogram, Gauge, Summary
import logging

# 系统指标
CPU_USAGE = Gauge('cpu_usage_percent', 'CPU usage percentage')
MEMORY_USAGE = Gauge('memory_usage_bytes', 'Memory usage in bytes')
DISK_USAGE = Gauge('disk_usage_percent', 'Disk usage percentage')

# 应用指标
REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP Requests', ['method', 'endpoint', 'status'])
REQUEST_DURATION = Histogram('http_request_duration_seconds', 'HTTP request duration', ['method', 'endpoint'])
ACTIVE_USERS = Gauge('active_users', 'Number of active users')

# 自定义指标收集器
class SystemMetricsCollector:
    """系统指标收集器"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def collect_system_metrics(self):
        """收集系统指标"""
        try:
            # CPU使用率
            cpu_percent = psutil.cpu_percent(interval=1)
            CPU_USAGE.set(cpu_percent)
            
            # 内存使用率
            memory = psutil.virtual_memory()
            MEMORY_USAGE.set(memory.used)
            
            # 磁盘使用率
            disk = psutil.disk_usage('/')
            disk_percent = (disk.used / disk.total) * 100
            DISK_USAGE.set(disk_percent)
            
        except Exception as e:
            self.logger.error(f"Failed to collect system metrics: {e}")

# 应用性能监控中间件
from flask import request
import time

class MonitoringMiddleware:
    """监控中间件"""
    
    def __init__(self, app):
        self.app = app
        self.setup_monitoring()
    
    def setup_monitoring(self):
        """设置监控"""
        # 注册before_request和after_request处理函数
        self.app.before_request(self.before_request)
        self.app.after_request(self.after_request)
    
    def before_request(self):
        """请求前处理"""
        request.start_time = time.time()
        ACTIVE_USERS.inc()
    
    def after_request(self, response):
        """响应后处理"""
        # 记录请求持续时间
        if hasattr(request, 'start_time'):
            duration = time.time() - request.start_time
            REQUEST_DURATION.labels(
                method=request.method,
                endpoint=request.endpoint or request.path
            ).observe(duration)
        
        # 记录请求计数
        REQUEST_COUNT.labels(
            method=request.method,
            endpoint=request.endpoint or request.path,
            status=response.status_code
        ).inc()
        
        ACTIVE_USERS.dec()
        return response

# 告警规则配置 (Prometheus rules)
"""
groups:
- name: app.rules
  rules:
  - alert: HighCPUUsage
    expr: cpu_usage_percent > 80
    for: 5m
    labels:
      severity: warning
    annotations:
      summary: "High CPU usage detected"
      description: "CPU usage is above 80% for more than 5 minutes"

  - alert: HighMemoryUsage
    expr: memory_usage_bytes / 1024 / 1024 / 1024 > 2
    for: 5m
    labels:
      severity: warning
    annotations:
      summary: "High memory usage detected"
      description: "Memory usage is above 2GB for more than 5 minutes"

  - alert: HighErrorRate
    expr: rate(http_requests_total{status=~"5.."}[5m]) / rate(http_requests_total[5m]) > 0.05
    for: 5m
    labels:
      severity: critical
    annotations:
      summary: "High error rate detected"
      description: "Error rate is above 5% for more than 5 minutes"
"""
```

### 4. 安全最佳实践
```python
# 安全部署配置
import os
import hashlib
from cryptography.fernet import Fernet

class SecureConfig:
    """安全配置管理"""
    
    def __init__(self):
        self.encryption_key = os.getenv('ENCRYPTION_KEY')
        if self.encryption_key:
            self.cipher = Fernet(self.encryption_key.encode())
    
    def get_secret(self, key: str) -> str:
        """安全获取密钥"""
        encrypted_value = os.getenv(f'ENCRYPTED_{key}')
        if not encrypted_value:
            raise ValueError(f"Encrypted secret {key} not found")
        
        if not self.encryption_key:
            raise ValueError("Encryption key not configured")
        
        return self.cipher.decrypt(encrypted_value.encode()).decode()

# 应用安全配置
class SecurityMiddleware:
    """安全中间件"""
    
    def __init__(self, app):
        self.app = app
        self.setup_security_headers()
    
    def setup_security_headers(self):
        """设置安全头"""
        @self.app.after_request
        def after_request(response):
            # 防止XSS攻击
            response.headers['X-Content-Type-Options'] = 'nosniff'
            response.headers['X-Frame-Options'] = 'DENY'
            response.headers['X-XSS-Protection'] = '1; mode=block'
            
            # 内容安全策略
            response.headers['Content-Security-Policy'] = "default-src 'self'"
            
            # 严格传输安全
            response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
            
            return response

# Docker安全最佳实践
"""
# Docker安全配置
FROM python:3.9-slim

# 不使用root用户
RUN addgroup --system appgroup &&\
    adduser --system --group appgroup appuser

# 最小化安装
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# 删除不必要的文件
RUN rm -rf /tmp/* /var/tmp/*

# 设置用户
USER appuser

# 只暴露必要端口
EXPOSE 8000

# 使用只读文件系统 (除了必要的目录)
# docker run --read-only -v /tmp:/tmp myapp
"""
```

## 快速入门提示

1. **本地开发环境搭建**：
   ```bash
   # 创建项目
   mkdir my-python-app
   cd my-python-app
   
   # 初始化Python环境
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # venv\Scripts\activate  # Windows
   
   # 安装基础依赖
   pip install flask gunicorn python-dotenv
   
   # 创建基础应用
   echo 'from flask import Flask
   app = Flask(__name__)
   
   @app.route("/")
   def hello():
       return "Hello, World!"
   
   if __name__ == "__main__":
       app.run(debug=True)' > app.py
   
   # 运行开发服务器
   python app.py
   ```

2. **Docker化应用**：
   ```bash
   # 创建Dockerfile
   echo 'FROM python:3.9-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   EXPOSE 8000
   CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]' > Dockerfile
   
   # 创建docker-compose.yml
   echo 'version: "3.8"
   services:
     web:
       build: .
       ports:
         - "8000:8000"
       environment:
         - FLASK_ENV=production' > docker-compose.yml
   
   # 构建并运行
   docker-compose up --build
   ```

3. **部署到云平台**：
   ```bash
   # Heroku部署
   # 创建Procfile
   echo 'web: gunicorn --bind 0.0.0.0:$PORT app:app' > Procfile
   
   # 创建runtime.txt
   echo 'python-3.9.7' > runtime.txt
   
   # 部署
   heroku create my-python-app
   git add .
   git commit -m "Initial commit"
   git push heroku main
   
   # AWS Elastic Beanstalk部署
   # 安装EB CLI
   pip install awsebcli
   
   # 初始化应用
   eb init -p python-3.9 my-python-app
   
   # 创建环境并部署
   eb create my-python-env
   eb open
   ```

4. **监控和日志**：
   ```bash
   # 安装监控工具
   pip install prometheus-client
   
   # 添加监控端点
   echo 'from prometheus_client import start_http_server, Counter
   import random
   import time
   
   REQUEST_COUNT = Counter("requests_total", "Total requests", ["method", "endpoint"])
   
   # 在应用中添加
   @app.route("/metrics")
   def metrics():
       from prometheus_client import generate_latest
       return generate_latest()' >> app.py
   
   # 启动监控服务器
   # start_http_server(8001)  # 在应用启动时添加
   ```

5. **学习资源推荐**：
   - 《Python部署实战》
   - Docker官方文档
   - Kubernetes官方文档
   - Prometheus监控系统文档
   - Twelve-Factor App方法论
   - AWS/GCP/Azure云平台文档