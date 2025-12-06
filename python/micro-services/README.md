# Python微服务知识点

## 核心概念速查

### 1. 微服务架构概述
- **定义**：一种架构模式，将单一应用程序开发为一套小型服务，每个服务都在自己的进程中运行，并通过轻量级机制（通常是HTTP资源API）进行通信
- **核心特征**：
  - 围绕业务能力构建
  - 自动化部署
  - 端点智能和管道笨拙
  - 去中心化治理
  - 去中心化数据管理
  - 基础设施自动化
  - 容错设计
  - 进化设计

### 2. 微服务优势与挑战
- **优势**：
  - 技术多样性：不同服务可以使用不同技术栈
  - 独立部署：服务可以独立部署和扩展
  - 团队自治：不同团队可以独立开发不同服务
  - 故障隔离：单个服务故障不会影响整个系统
- **挑战**：
  - 分布式系统复杂性
  - 网络延迟和故障
  - 数据一致性
  - 运维复杂性
  - 调试困难

### 3. Python微服务框架
- **Flask**：轻量级框架，适合构建小型微服务
- **FastAPI**：现代、快速（高性能）的Web框架，支持异步编程
- **Sanic**：异步Python Web服务器和框架
- **Tornado**：异步网络库和Web框架
- **Nameko**：专门用于构建微服务的Python框架

### 4. 微服务核心组件

#### 服务发现
```python
# 使用Consul进行服务发现示例
import consul
import requests

class ServiceRegistry:
    def __init__(self, host='localhost', port=8500):
        self.consul = consul.Consul(host=host, port=port)
    
    def register_service(self, service_name, service_id, address, port):
        """注册服务"""
        self.consul.agent.service.register(
            name=service_name,
            service_id=service_id,
            address=address,
            port=port
        )
    
    def deregister_service(self, service_id):
        """注销服务"""
        self.consul.agent.service.deregister(service_id)
    
    def discover_service(self, service_name):
        """发现服务"""
        services = self.consul.agent.services()
        for service_id, service in services.items():
            if service['Service'] == service_name:
                return service
        return None

# 使用示例
registry = ServiceRegistry()
registry.register_service('user-service', 'user-service-1', '192.168.1.100', 5000)
```

#### 配置管理
```python
# 使用环境变量和配置中心
import os
from typing import Optional

class Config:
    """配置管理类"""
    
    # 数据库配置
    DATABASE_URL: str = os.getenv('DATABASE_URL', 'sqlite:///app.db')
    REDIS_URL: str = os.getenv('REDIS_URL', 'redis://localhost:6379/0')
    
    # 服务配置
    SERVICE_NAME: str = os.getenv('SERVICE_NAME', 'default-service')
    SERVICE_PORT: int = int(os.getenv('SERVICE_PORT', '5000'))
    
    # 安全配置
    SECRET_KEY: str = os.getenv('SECRET_KEY', 'dev-secret-key')
    JWT_EXPIRATION_DELTA: int = int(os.getenv('JWT_EXPIRATION_DELTA', '3600'))
    
    # 第三方服务
    AUTH_SERVICE_URL: str = os.getenv('AUTH_SERVICE_URL', 'http://auth-service:5000')
    
    @classmethod
    def from_dict(cls, config_dict: dict):
        """从字典创建配置实例"""
        instance = cls()
        for key, value in config_dict.items():
            if hasattr(instance, key):
                setattr(instance, key, value)
        return instance

# 使用配置
config = Config()
print(f"Service running on port: {config.SERVICE_PORT}")
```

#### API网关
```python
# 使用FastAPI构建简单的API网关
from fastapi import FastAPI, HTTPException, Request
import httpx
import asyncio

app = FastAPI(title="API Gateway")

# 服务配置
SERVICES = {
    "user-service": "http://user-service:5000",
    "order-service": "http://order-service:5001",
    "product-service": "http://product-service:5002"
}

# 路由映射
ROUTE_MAPPING = {
    "/api/users": "user-service",
    "/api/orders": "order-service",
    "/api/products": "product-service"
}

@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def gateway(request: Request, path: str):
    """API网关路由"""
    # 确定目标服务
    target_service = None
    for route_prefix, service_name in ROUTE_MAPPING.items():
        if path.startswith(route_prefix.lstrip('/')):
            target_service = service_name
            break
    
    if not target_service:
        raise HTTPException(status_code=404, detail="Service not found")
    
    # 构建目标URL
    target_url = f"{SERVICES[target_service]}/{path}"
    
    # 转发请求
    async with httpx.AsyncClient() as client:
        try:
            # 获取请求内容
            body = await request.body()
            headers = dict(request.headers)
            
            # 转发请求
            response = await client.request(
                method=request.method,
                url=target_url,
                headers=headers,
                content=body
            )
            
            return response.json()
        except httpx.RequestError as e:
            raise HTTPException(status_code=503, detail=f"Service unavailable: {str(e)}")

# 健康检查端点
@app.get("/health")
async def health_check():
    """健康检查"""
    service_status = {}
    
    async def check_service(name, url):
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(f"{url}/health", timeout=5.0)
                service_status[name] = "healthy" if response.status_code == 200 else "unhealthy"
        except:
            service_status[name] = "down"
    
    # 并发检查所有服务
    tasks = [check_service(name, url) for name, url in SERVICES.items()]
    await asyncio.gather(*tasks)
    
    return {
        "status": "healthy" if all(status == "healthy" for status in service_status.values()) else "degraded",
        "services": service_status
    }
```

#### 断路器模式
```python
# 实现断路器模式
import time
from enum import Enum
from typing import Callable, Any, Optional

class CircuitState(Enum):
    CLOSED = "closed"      # 正常状态
    OPEN = "open"          # 断路状态
    HALF_OPEN = "half_open"  # 半开状态

class CircuitBreaker:
    def __init__(self, failure_threshold: int = 5, timeout: int = 60):
        self.failure_threshold = failure_threshold  # 失败阈值
        self.timeout = timeout                      # 超时时间（秒）
        self.failure_count = 0                     # 失败计数
        self.last_failure_time = None              # 最后失败时间
        self.state = CircuitState.CLOSED           # 初始状态
        
    def call(self, func: Callable, *args, **kwargs) -> Any:
        """调用受保护的函数"""
        if self.state == CircuitState.OPEN:
            if self._should_attempt_reset():
                self.state = CircuitState.HALF_OPEN
            else:
                raise Exception("Circuit breaker is OPEN")
        
        try:
            result = func(*args, **kwargs)
            self._on_success()
            return result
        except Exception as e:
            self._on_failure()
            raise e
    
    def _should_attempt_reset(self) -> bool:
        """检查是否应该尝试重置"""
        return (self.last_failure_time is not None and 
                time.time() - self.last_failure_time > self.timeout)
    
    def _on_success(self):
        """成功时的处理"""
        self.failure_count = 0
        self.last_failure_time = None
        if self.state == CircuitState.HALF_OPEN:
            self.state = CircuitState.CLOSED
    
    def _on_failure(self):
        """失败时的处理"""
        self.failure_count += 1
        self.last_failure_time = time.time()
        
        if self.failure_count >= self.failure_threshold:
            self.state = CircuitState.OPEN

# 使用示例
import requests

breaker = CircuitBreaker(failure_threshold=3, timeout=30)

def call_external_service():
    response = requests.get("http://external-api.com/data")
    response.raise_for_status()
    return response.json()

# 在微服务中使用断路器
def get_external_data():
    try:
        return breaker.call(call_external_service)
    except Exception as e:
        # 降级处理
        return {"data": [], "fallback": True}
```

## 常见面试问题

### 1. 微服务与单体架构的区别？
答：微服务和单体架构的主要区别：

```python
# 单体架构示例
class MonolithicApplication:
    def __init__(self):
        self.user_service = UserService()
        self.order_service = OrderService()
        self.payment_service = PaymentService()
        self.inventory_service = InventoryService()
    
    def process_order(self, user_id, items):
        # 所有业务逻辑在同一个应用中
        user = self.user_service.get_user(user_id)
        order = self.order_service.create_order(user, items)
        payment = self.payment_service.process_payment(order)
        inventory = self.inventory_service.update_inventory(items)
        return {"order": order, "payment": payment, "inventory": inventory}

# 微服务架构示例
class MicroservicesArchitecture:
    def __init__(self):
        self.user_service_url = "http://user-service:5000"
        self.order_service_url = "http://order-service:5001"
        self.payment_service_url = "http://payment-service:5002"
        self.inventory_service_url = "http://inventory-service:5003"
    
    async def process_order(self, user_id, items):
        # 调用不同的微服务
        user = await self.call_service(self.user_service_url, f"/users/{user_id}")
        order = await self.call_service(self.order_service_url, "/orders", 
                                       method="POST", data={"user_id": user_id, "items": items})
        payment = await self.call_service(self.payment_service_url, "/payments",
                                         method="POST", data={"order_id": order["id"]})
        inventory = await self.call_service(self.inventory_service_url, "/inventory/update",
                                           method="POST", data={"items": items})
        return {"order": order, "payment": payment, "inventory": inventory}
    
    async def call_service(self, base_url, endpoint, method="GET", data=None):
        # 实际实现中会使用httpx或其他HTTP客户端
        pass

# 主要区别对比：
"""
1. 部署方式：
   - 单体：整个应用作为一个单元部署
   - 微服务：每个服务独立部署

2. 开发方式：
   - 单体：所有代码在一个项目中
   - 微服务：不同服务可以使用不同技术栈

3. 扩展性：
   - 单体：整体扩展
   - 微服务：按需扩展特定服务

4. 故障影响：
   - 单体：一个模块故障可能影响整个应用
   - 微服务：单个服务故障不影响其他服务

5. 复杂性：
   - 单体：开发相对简单，但随着规模增长变得复杂
   - 微服务：分布式系统复杂性，但单个服务相对简单
"""
```

### 2. 如何处理微服务间的数据一致性？
答：微服务间数据一致性处理的几种方案：

```python
# 1. Saga模式 - 最终一致性
class OrderSaga:
    def __init__(self, order_service, payment_service, inventory_service):
        self.order_service = order_service
        self.payment_service = payment_service
        self.inventory_service = inventory_service
    
    async def create_order(self, user_id, items):
        """创建订单的Saga流程"""
        order = None
        payment = None
        inventory_updated = False
        
        try:
            # 步骤1：创建订单
            order = await self.order_service.create_order(user_id, items)
            
            # 步骤2：处理支付
            payment = await self.payment_service.process_payment(order["id"], order["total"])
            
            # 步骤3：更新库存
            inventory_updated = await self.inventory_service.update_inventory(items)
            
            # 更新订单状态为完成
            await self.order_service.update_order_status(order["id"], "completed")
            
            return {"order": order, "status": "success"}
            
        except Exception as e:
            # 补偿操作
            if inventory_updated:
                await self.inventory_service.revert_inventory(items)
            
            if payment:
                await self.payment_service.refund_payment(payment["id"])
            
            if order:
                await self.order_service.cancel_order(order["id"])
            
            raise e

# 2. 事件驱动架构
class EventPublisher:
    def __init__(self, event_bus):
        self.event_bus = event_bus
    
    async def publish_event(self, event_type, data):
        """发布事件"""
        event = {
            "type": event_type,
            "data": data,
            "timestamp": time.time(),
            "id": str(uuid.uuid4())
        }
        await self.event_bus.publish(event)

class OrderService:
    def __init__(self, event_publisher):
        self.event_publisher = event_publisher
    
    async def create_order(self, user_id, items):
        """创建订单并发布事件"""
        order = self._create_order_record(user_id, items)
        
        # 发布订单创建事件
        await self.event_publisher.publish_event("order_created", {
            "order_id": order["id"],
            "user_id": user_id,
            "items": items
        })
        
        return order

class PaymentService:
    async def handle_order_created(self, event):
        """处理订单创建事件"""
        try:
            payment = await self.process_payment(
                event["data"]["order_id"], 
                self._calculate_total(event["data"]["items"])
            )
            
            # 发布支付成功事件
            await self.event_publisher.publish_event("payment_processed", {
                "order_id": event["data"]["order_id"],
                "payment_id": payment["id"]
            })
        except Exception as e:
            # 发布支付失败事件
            await self.event_publisher.publish_event("payment_failed", {
                "order_id": event["data"]["order_id"],
                "error": str(e)
            })

# 3. 分布式事务（两阶段提交）
class DistributedTransactionManager:
    def __init__(self):
        self.participants = []
    
    def enlist_participant(self, participant):
        """注册参与者"""
        self.participants.append(participant)
    
    async def execute_transaction(self, transaction_func):
        """执行分布式事务"""
        transaction_id = str(uuid.uuid4())
        
        try:
            # 第一阶段：准备阶段
            prepared_results = []
            for participant in self.participants:
                result = await participant.prepare(transaction_id)
                prepared_results.append(result)
            
            # 检查所有参与者是否准备就绪
            if not all(prepared_results):
                raise Exception("Not all participants are ready")
            
            # 执行业务逻辑
            result = await transaction_func()
            
            # 第二阶段：提交阶段
            for participant in self.participants:
                await participant.commit(transaction_id)
            
            return result
            
        except Exception as e:
            # 回滚所有参与者
            for participant in self.participants:
                try:
                    await participant.rollback(transaction_id)
                except:
                    pass  # 记录日志但继续回滚其他参与者
            raise e
```

### 3. 如何实现服务间通信？
答：微服务间通信的几种方式：

```python
# 1. 同步通信 - REST API
import httpx
import asyncio

class RestApiClient:
    def __init__(self, base_url: str, timeout: int = 30):
        self.base_url = base_url
        self.timeout = timeout
        self.client = httpx.AsyncClient(timeout=timeout)
    
    async def get(self, endpoint: str, params: dict = None):
        """GET请求"""
        url = f"{self.base_url}{endpoint}"
        response = await self.client.get(url, params=params)
        response.raise_for_status()
        return response.json()
    
    async def post(self, endpoint: str, data: dict = None):
        """POST请求"""
        url = f"{self.base_url}{endpoint}"
        response = await self.client.post(url, json=data)
        response.raise_for_status()
        return response.json()
    
    async def put(self, endpoint: str, data: dict = None):
        """PUT请求"""
        url = f"{self.base_url}{endpoint}"
        response = await self.client.put(url, json=data)
        response.raise_for_status()
        return response.json()
    
    async def delete(self, endpoint: str):
        """DELETE请求"""
        url = f"{self.base_url}{endpoint}"
        response = await self.client.delete(url)
        response.raise_for_status()
        return response.json()

# 2. 异步通信 - 消息队列
import asyncio
import aioredis
import json

class MessageQueue:
    def __init__(self, redis_url: str):
        self.redis_url = redis_url
        self.redis = None
    
    async def connect(self):
        """连接到Redis"""
        self.redis = await aioredis.from_url(self.redis_url)
    
    async def publish(self, channel: str, message: dict):
        """发布消息"""
        await self.redis.publish(channel, json.dumps(message))
    
    async def subscribe(self, channel: str, handler):
        """订阅消息"""
        pubsub = self.redis.pubsub()
        await pubsub.subscribe(channel)
        
        async for message in pubsub.listen():
            if message["type"] == "message":
                data = json.loads(message["data"])
                await handler(data)

# 3. gRPC通信
import grpc
from concurrent import futures
import user_pb2
import user_pb2_grpc

class UserServiceServicer(user_pb2_grpc.UserServiceServicer):
    async def GetUser(self, request, context):
        """获取用户信息"""
        # 实际业务逻辑
        user = self._get_user_from_db(request.user_id)
        if user:
            return user_pb2.UserResponse(
                user_id=user["id"],
                name=user["name"],
                email=user["email"]
            )
        else:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("User not found")
            return user_pb2.UserResponse()
    
    def _get_user_from_db(self, user_id):
        # 数据库查询逻辑
        pass

# 启动gRPC服务
def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_pb2_grpc.add_UserServiceServicer_to_server(UserServiceServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    server.wait_for_termination()
```

### 4. 如何监控微服务？
答：微服务监控的关键方面：

```python
# 1. 健康检查
from fastapi import FastAPI
import psutil
import asyncio

app = FastAPI()

@app.get("/health")
async def health_check():
    """基础健康检查"""
    return {"status": "healthy"}

@app.get("/health/detailed")
async def detailed_health_check():
    """详细健康检查"""
    # 检查CPU使用率
    cpu_percent = psutil.cpu_percent(interval=1)
    
    # 检查内存使用率
    memory = psutil.virtual_memory()
    
    # 检查磁盘使用率
    disk = psutil.disk_usage('/')
    
    # 检查数据库连接
    db_healthy = await check_database_connection()
    
    # 检查外部服务
    external_services_healthy = await check_external_services()
    
    overall_healthy = (
        cpu_percent < 80 and 
        memory.percent < 80 and 
        disk.percent < 80 and 
        db_healthy and 
        external_services_healthy
    )
    
    return {
        "status": "healthy" if overall_healthy else "unhealthy",
        "details": {
            "cpu_percent": cpu_percent,
            "memory_percent": memory.percent,
            "disk_percent": disk.percent,
            "database": "healthy" if db_healthy else "unhealthy",
            "external_services": "healthy" if external_services_healthy else "unhealthy"
        }
    }

async def check_database_connection():
    """检查数据库连接"""
    try:
        # 实际的数据库连接检查逻辑
        return True
    except:
        return False

async def check_external_services():
    """检查外部服务"""
    try:
        # 检查依赖的外部服务
        return True
    except:
        return False

# 2. 指标收集
from prometheus_client import Counter, Histogram, Gauge
import time

# 定义指标
REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP Requests', ['method', 'endpoint', 'status'])
REQUEST_DURATION = Histogram('http_request_duration_seconds', 'HTTP request duration', ['method', 'endpoint'])
ACTIVE_CONNECTIONS = Gauge('active_connections', 'Number of active connections')

class MetricsMiddleware:
    def __init__(self, app):
        self.app = app
    
    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        
        start_time = time.time()
        method = scope["method"]
        endpoint = scope["path"]
        
        # 增加活跃连接数
        ACTIVE_CONNECTIONS.inc()
        
        # 包装send方法以捕获响应状态
        original_send = send
        status_code = [200]  # 默认状态码
        
        async def wrapped_send(message):
            if message["type"] == "http.response.start":
                status_code[0] = message["status"]
            await original_send(message)
        
        try:
            await self.app(scope, receive, wrapped_send)
        finally:
            # 记录指标
            REQUEST_COUNT.labels(method=method, endpoint=endpoint, status=status_code[0]).inc()
            REQUEST_DURATION.labels(method=method, endpoint=endpoint).observe(time.time() - start_time)
            ACTIVE_CONNECTIONS.dec()

# 3. 分布式追踪
import uuid
from typing import Optional

class TraceContext:
    def __init__(self, trace_id: str = None, span_id: str = None, parent_span_id: str = None):
        self.trace_id = trace_id or str(uuid.uuid4())
        self.span_id = span_id or str(uuid.uuid4())
        self.parent_span_id = parent_span_id
    
    def to_headers(self) -> dict:
        """转换为HTTP头部"""
        return {
            'X-Trace-ID': self.trace_id,
            'X-Span-ID': self.span_id,
            'X-Parent-Span-ID': self.parent_span_id or ''
        }
    
    @classmethod
    def from_headers(cls, headers: dict):
        """从HTTP头部创建"""
        return cls(
            trace_id=headers.get('X-Trace-ID'),
            span_id=headers.get('X-Span-ID'),
            parent_span_id=headers.get('X-Parent-Span-ID') or None
        )

class TracingMiddleware:
    def __init__(self, app, service_name: str):
        self.app = app
        self.service_name = service_name
    
    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        
        # 从请求头获取追踪上下文
        headers = dict(scope.get("headers", []))
        trace_context = TraceContext.from_headers({
            'X-Trace-ID': headers.get(b'x-trace-id', b'').decode(),
            'X-Span-ID': headers.get(b'x-span-id', b'').decode(),
            'X-Parent-Span-ID': headers.get(b'x-parent-span-id', b'').decode()
        })
        
        # 记录进入时间
        start_time = time.time()
        
        # 包装send方法以记录响应
        original_send = send
        
        async def traced_send(message):
            if message["type"] == "http.response.start":
                # 记录请求处理完成
                duration = time.time() - start_time
                print(f"Trace: {trace_context.trace_id}, Span: {trace_context.span_id}, "
                      f"Service: {self.service_name}, Duration: {duration:.3f}s")
            await original_send(message)
        
        await self.app(scope, receive, traced_send)
```

### 5. 如何处理微服务的安全性？
答：微服务安全性的关键考虑：

```python
# 1. 认证和授权
import jwt
import hashlib
from datetime import datetime, timedelta
from typing import Optional

class AuthService:
    def __init__(self, secret_key: str):
        self.secret_key = secret_key
    
    def generate_token(self, user_id: str, roles: list = None) -> str:
        """生成JWT令牌"""
        payload = {
            'user_id': user_id,
            'roles': roles or [],
            'exp': datetime.utcnow() + timedelta(hours=24),
            'iat': datetime.utcnow()
        }
        return jwt.encode(payload, self.secret_key, algorithm='HS256')
    
    def verify_token(self, token: str) -> Optional[dict]:
        """验证JWT令牌"""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=['HS256'])
            return payload
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None
    
    def hash_password(self, password: str) -> str:
        """哈希密码"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def verify_password(self, password: str, hashed: str) -> bool:
        """验证密码"""
        return self.hash_password(password) == hashed

# 2. API网关安全
from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

app = FastAPI()
auth_scheme = HTTPBearer()
auth_service = AuthService("your-secret-key")

async def verify_token(credentials: HTTPAuthorizationCredentials = Depends(auth_scheme)):
    """验证令牌依赖"""
    token = credentials.credentials
    payload = auth_service.verify_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return payload

@app.get("/api/protected")
async def protected_endpoint(user_payload: dict = Depends(verify_token)):
    """受保护的端点"""
    return {"message": f"Hello, user {user_payload['user_id']}"}

# 3. 服务间通信安全
import ssl
import httpx

class SecureServiceClient:
    def __init__(self, base_url: str, cert_file: str = None, key_file: str = None):
        self.base_url = base_url
        self.client = None
        
        if cert_file and key_file:
            # 配置客户端证书
            context = ssl.create_default_context()
            context.load_cert_chain(cert_file, key_file)
            self.client = httpx.AsyncClient(verify=context)
        else:
            self.client = httpx.AsyncClient()
    
    async def secure_request(self, method: str, endpoint: str, token: str, data: dict = None):
        """安全的HTTP请求"""
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
        
        url = f"{self.base_url}{endpoint}"
        
        if method.upper() == "GET":
            response = await self.client.get(url, headers=headers)
        elif method.upper() == "POST":
            response = await self.client.post(url, headers=headers, json=data)
        elif method.upper() == "PUT":
            response = await self.client.put(url, headers=headers, json=data)
        elif method.upper() == "DELETE":
            response = await self.client.delete(url, headers=headers)
        
        response.raise_for_status()
        return response.json()

# 4. 数据传输加密
from cryptography.fernet import Fernet
import os

class DataEncryption:
    def __init__(self, key: str = None):
        if key:
            self.key = key.encode()
        else:
            self.key = os.environ.get('ENCRYPTION_KEY', Fernet.generate_key())
        self.cipher = Fernet(self.key)
    
    def encrypt(self, data: str) -> bytes:
        """加密数据"""
        return self.cipher.encrypt(data.encode())
    
    def decrypt(self, encrypted_data: bytes) -> str:
        """解密数据"""
        return self.cipher.decrypt(encrypted_data).decode()

# 5. 速率限制
from collections import defaultdict
import time

class RateLimiter:
    def __init__(self, max_requests: int = 100, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = defaultdict(list)  # client_id -> [timestamps]
    
    def is_allowed(self, client_id: str) -> bool:
        """检查是否允许请求"""
        now = time.time()
        # 清理过期的请求记录
        self.requests[client_id] = [
            timestamp for timestamp in self.requests[client_id]
            if now - timestamp < self.window_seconds
        ]
        
        # 检查是否超过限制
        if len(self.requests[client_id]) >= self.max_requests:
            return False
        
        # 记录当前请求
        self.requests[client_id].append(now)
        return True

rate_limiter = RateLimiter(max_requests=100, window_seconds=60)

@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    """速率限制中间件"""
    client_id = request.client.host
    if not rate_limiter.is_allowed(client_id):
        raise HTTPException(status_code=429, detail="Too Many Requests")
    
    response = await call_next(request)
    return response
```

## 最佳实践

### 1. 服务设计原则
```python
# 1. 单一职责原则
class UserService:
    """专注于用户相关的业务逻辑"""
    def create_user(self, user_data):
        pass
    
    def get_user(self, user_id):
        pass
    
    def update_user(self, user_id, update_data):
        pass

class OrderService:
    """专注于订单相关的业务逻辑"""
    def create_order(self, order_data):
        pass
    
    def get_order(self, order_id):
        pass

# 2. 领域驱动设计
class User:
    def __init__(self, user_id, email, password_hash):
        self.user_id = user_id
        self.email = email
        self.password_hash = password_hash
        self._validate()
    
    def _validate(self):
        """领域验证"""
        if not self.email or '@' not in self.email:
            raise ValueError("Invalid email")
        
        if not self.password_hash or len(self.password_hash) < 8:
            raise ValueError("Invalid password")

# 3. API设计最佳实践
from pydantic import BaseModel, validator
from typing import Optional

class CreateUserRequest(BaseModel):
    email: str
    password: str
    name: Optional[str] = None
    
    @validator('email')
    def validate_email(cls, v):
        if '@' not in v:
            raise ValueError('Invalid email format')
        return v
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters')
        return v

class UserResponse(BaseModel):
    user_id: str
    email: str
    name: Optional[str] = None
    created_at: str

# 4. 错误处理
class ServiceError(Exception):
    """服务基础异常"""
    def __init__(self, message: str, error_code: str, status_code: int = 400):
        self.message = message
        self.error_code = error_code
        self.status_code = status_code
        super().__init__(self.message)

class UserNotFoundError(ServiceError):
    """用户未找到异常"""
    def __init__(self, user_id: str):
        super().__init__(
            message=f"User {user_id} not found",
            error_code="USER_NOT_FOUND",
            status_code=404
        )

# 5. 日志记录
import logging
import json
from datetime import datetime

class StructuredLogger:
    def __init__(self, name: str):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.INFO)
        
        # 配置结构化日志处理器
        handler = logging.StreamHandler()
        formatter = logging.Formatter('%(message)s')
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)
    
    def info(self, message: str, **kwargs):
        """记录信息日志"""
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": "INFO",
            "message": message,
            **kwargs
        }
        self.logger.info(json.dumps(log_entry))
    
    def error(self, message: str, exception: Exception = None, **kwargs):
        """记录错误日志"""
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": "ERROR",
            "message": message,
            **kwargs
        }
        
        if exception:
            log_entry["exception"] = str(exception)
            log_entry["exception_type"] = type(exception).__name__
        
        self.logger.error(json.dumps(log_entry))
```

### 2. 部署和运维最佳实践
```python
# 1. Docker容器化
"""
# Dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "5000"]
"""

# 2. Docker Compose编排
"""
version: '3.8'
services:
  user-service:
    build: ./user-service
    ports:
      - "5000:5000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/userdb
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - db
      - redis
  
  order-service:
    build: ./order-service
    ports:
      - "5001:5000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/orderdb
      - USER_SERVICE_URL=http://user-service:5000
    depends_on:
      - db
  
  api-gateway:
    build: ./api-gateway
    ports:
      - "8000:8000"
    depends_on:
      - user-service
      - order-service
  
  db:
    image: postgres:13
    environment:
      - POSTGRES_DB=myapp
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
    volumes:
      - postgres_data:/var/lib/postgresql/data
  
  redis:
    image: redis:6-alpine

volumes:
  postgres_data:
"""

# 3. Kubernetes部署
"""
# deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: user-service
spec:
  replicas: 3
  selector:
    matchLabels:
      app: user-service
  template:
    metadata:
      labels:
        app: user-service
    spec:
      containers:
      - name: user-service
        image: myrepo/user-service:latest
        ports:
        - containerPort: 5000
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: db-secret
              key: url
        readinessProbe:
          httpGet:
            path: /health
            port: 5000
          initialDelaySeconds: 5
          periodSeconds: 10
        livenessProbe:
          httpGet:
            path: /health
            port: 5000
          initialDelaySeconds: 30
          periodSeconds: 10
"""

# 4. 配置管理
import yaml
import os

class ConfigManager:
    def __init__(self, config_file: str = None):
        self.config_file = config_file or 'config.yaml'
        self.config = self._load_config()
    
    def _load_config(self):
        """加载配置"""
        # 首先从环境变量加载
        config = {
            'database': {
                'url': os.getenv('DATABASE_URL', 'sqlite:///default.db')
            },
            'redis': {
                'url': os.getenv('REDIS_URL', 'redis://localhost:6379/0')
            },
            'jwt': {
                'secret': os.getenv('JWT_SECRET', 'default-secret'),
                'expires_in': int(os.getenv('JWT_EXPIRES_IN', '3600'))
            }
        }
        
        # 然后从配置文件覆盖
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                file_config = yaml.safe_load(f)
                config.update(file_config)
        
        return config
    
    def get(self, key: str, default=None):
        """获取配置值"""
        keys = key.split('.')
        value = self.config
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default

# 5. 监控和告警
import asyncio
from prometheus_client import start_http_server, Counter

# 启动Prometheus指标服务器
def start_metrics_server(port: int = 8000):
    """启动指标服务器"""
    start_http_server(port)

# 自定义指标
SERVICE_REQUESTS = Counter('service_requests_total', 'Total service requests', ['service', 'endpoint'])
SERVICE_ERRORS = Counter('service_errors_total', 'Total service errors', ['service', 'error_type'])

class MonitoringMiddleware:
    def __init__(self, service_name: str):
        self.service_name = service_name
    
    async def record_request(self, endpoint: str):
        """记录请求"""
        SERVICE_REQUESTS.labels(service=self.service_name, endpoint=endpoint).inc()
    
    async def record_error(self, error_type: str):
        """记录错误"""
        SERVICE_ERRORS.labels(service=self.service_name, error_type=error_type).inc()
```

### 3. 测试最佳实践
```python
# 1. 单元测试
import pytest
from unittest.mock import Mock, patch

class TestUserService:
    def setup_method(self):
        self.user_service = UserService()
        self.mock_db = Mock()
        self.user_service.db = self.mock_db
    
    def test_create_user_success(self):
        """测试成功创建用户"""
        user_data = {"email": "test@example.com", "password": "password123"}
        self.mock_db.create_user.return_value = {"user_id": "123", "email": "test@example.com"}
        
        result = self.user_service.create_user(user_data)
        
        assert result["user_id"] == "123"
        self.mock_db.create_user.assert_called_once_with(user_data)
    
    def test_create_user_invalid_email(self):
        """测试无效邮箱"""
        user_data = {"email": "invalid-email", "password": "password123"}
        
        with pytest.raises(ValueError, match="Invalid email"):
            self.user_service.create_user(user_data)

# 2. 集成测试
@pytest.mark.integration
class TestUserRepository:
    def setup_method(self):
        self.db_url = "sqlite:///:memory:"
        self.repo = UserRepository(self.db_url)
        # 创建表
        self.repo.create_tables()
    
    def test_create_and_retrieve_user(self):
        """测试创建和检索用户"""
        user_data = {"email": "test@example.com", "password_hash": "hash123"}
        
        # 创建用户
        created_user = self.repo.create_user(user_data)
        assert created_user["user_id"] is not None
        assert created_user["email"] == "test@example.com"
        
        # 检索用户
        retrieved_user = self.repo.get_user(created_user["user_id"])
        assert retrieved_user["email"] == "test@example.com"

# 3. 契约测试
from pact import Consumer, Provider

pact = Consumer('UserService').has_pact_with(Provider('AuthService'))

def test_auth_service_integration():
    """测试与认证服务的集成"""
    expected_response = {
        "user_id": "123",
        "email": "test@example.com",
        "is_authenticated": True
    }
    
    (pact
     .given('user exists')
     .upon_receiving('a request for user authentication')
     .with_request('post', '/authenticate', body={'token': 'valid-token'})
     .will_respond_with(200, body=expected_response))
    
    with pact:
        result = auth_service.authenticate('valid-token')
        assert result == expected_response

# 4. 性能测试
import time
import asyncio

@pytest.mark.performance
class TestPerformance:
    def test_user_creation_performance(self):
        """测试用户创建性能"""
        user_service = UserService()
        
        start_time = time.time()
        for i in range(100):
            user_data = {"email": f"user{i}@example.com", "password": "password123"}
            user_service.create_user(user_data)
        
        elapsed_time = time.time() - start_time
        assert elapsed_time < 5.0  # 100个用户创建应在5秒内完成
    
    @pytest.mark.asyncio
    async def test_concurrent_user_creation(self):
        """测试并发用户创建"""
        user_service = UserService()
        
        async def create_user_task(i):
            user_data = {"email": f"user{i}@example.com", "password": "password123"}
            return user_service.create_user(user_data)
        
        start_time = time.time()
        tasks = [create_user_task(i) for i in range(50)]
        await asyncio.gather(*tasks)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 3.0  # 50个并发用户创建应在3秒内完成
```

## 快速入门提示

1. **环境搭建**：
   ```bash
   # 创建项目目录
   mkdir microservice-example
   cd microservice-example
   
   # 初始化Python环境
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # venv\Scripts\activate  # Windows
   
   # 安装依赖
   pip install fastapi uvicorn httpx aioredis prometheus-client python-jose[cryptography] passlib[bcrypt]
   
   # 安装开发依赖
   pip install pytest pytest-asyncio pytest-cov black flake8
   
   # 创建基本项目结构
   mkdir user-service order-service api-gateway
   ```

2. **第一个微服务**：
   ```python
   # user-service/main.py
   from fastapi import FastAPI
   import uvicorn
   
   app = FastAPI(title="User Service")
   
   @app.get("/")
   async def root():
       return {"message": "User Service"}
   
   @app.get("/health")
   async def health_check():
       return {"status": "healthy"}
   
   if __name__ == "__main__":
       uvicorn.run(app, host="0.0.0.0", port=5000)
   ```

3. **运行服务**：
   ```bash
   # 启动用户服务
   cd user-service
   python main.py
   
   # 测试服务
   curl http://localhost:5000/
   curl http://localhost:5000/health
   ```

4. **学习路径**：
   - 理解微服务基本概念和架构模式
   - 学习服务拆分和领域建模
   - 掌握服务间通信机制
   - 实践服务发现和负载均衡
   - 学习分布式事务和数据一致性
   - 了解监控、日志和追踪
   - 实践部署和运维

5. **推荐资源**：
   - 《微服务设计》 by Sam Newman
   - 《微服务架构设计模式》 by Chris Richardson
   - FastAPI官方文档
   - Docker官方文档
   - Kubernetes官方文档
   - Prometheus监控系统文档