# Python Web框架知识点

## 核心概念速查

### 1. Flask
- **特点**：轻量级、模块化、易于扩展
- **适用场景**：小型应用、API服务、微服务
- **依赖**：`pip install flask`
- **快速示例**：
  ```python
  from flask import Flask, request, jsonify
  
  # 创建Flask应用实例
  app = Flask(__name__)
  
  # 定义路由
  @app.route('/')
  def hello_world():
      return 'Hello, World!'
  
  # 带参数的路由
  @app.route('/user/<username>')
  def show_user_profile(username):
      return f'User: {username}'
  
  # POST请求示例
  @app.route('/api/data', methods=['POST'])
  def handle_data():
      data = request.get_json()
      result = {'received': data}
      return jsonify(result), 201
  
  # 错误处理
  @app.errorhandler(404)
  def page_not_found(e):
      return {'error': 'Page not found'}, 404
  
  # 启动应用
  if __name__ == '__main__':
      app.run(debug=True, host='0.0.0.0', port=5000)
  ```

### 2. Django
- **特点**：全功能、MVC架构、内置管理后台、ORM
- **适用场景**：大型应用、内容管理系统、复杂Web平台
- **依赖**：`pip install django`
- **快速示例**：
  ```python
  # 1. 创建项目
  # django-admin startproject mysite
  # cd mysite
  # python manage.py startapp polls
  
  # 2. 在polls/models.py中定义模型
  from django.db import models
  
  class Question(models.Model):
      question_text = models.CharField(max_length=200)
      pub_date = models.DateTimeField('date published')
      
      def __str__(self):
          return self.question_text
  
  class Choice(models.Model):
      question = models.ForeignKey(Question, on_delete=models.CASCADE)
      choice_text = models.CharField(max_length=200)
      votes = models.IntegerField(default=0)
      
      def __str__(self):
          return self.choice_text
  
  # 3. 在polls/views.py中定义视图
  from django.http import HttpResponse
  from .models import Question
  
  def index(request):
      latest_question_list = Question.objects.order_by('-pub_date')[:5]
      output = ', '.join([q.question_text for q in latest_question_list])
      return HttpResponse(output)
  
  # 4. 使用Django REST框架创建API
  # pip install djangorestframework
  # 在settings.py中添加'rest_framework'
  
  from rest_framework import serializers, viewsets
  
  class QuestionSerializer(serializers.HyperlinkedModelSerializer):
      class Meta:
          model = Question
          fields = ['id', 'question_text', 'pub_date']
  
  class QuestionViewSet(viewsets.ModelViewSet):
      queryset = Question.objects.all()
      serializer_class = QuestionSerializer
  ```

### 3. FastAPI
- **特点**：高性能、自动API文档、类型提示、异步支持
- **适用场景**：API开发、微服务、需要高性能的Web应用
- **依赖**：`pip install fastapi uvicorn`
- **快速示例**：
  ```python
  from fastapi import FastAPI, Query, Path, HTTPException
  from pydantic import BaseModel
  from typing import List, Optional
  import uvicorn
  
  # 创建FastAPI应用实例
  app = FastAPI(title="示例API", description="FastAPI示例文档", version="0.1.0")
  
  # 定义数据模型
  class Item(BaseModel):
      name: str
      description: Optional[str] = None
      price: float
      tax: Optional[float] = None
      tags: List[str] = []
  
  # 根路径
  @app.get("/")
  async def root():
      return {"message": "Hello World"}
  
  # 带路径参数和查询参数的GET请求
  @app.get("/items/{item_id}")
  async def read_item(
      item_id: int = Path(..., description="物品ID"),
      q: Optional[str] = Query(None, description="查询参数")
  ):
      result = {"item_id": item_id}
      if q:
          result.update({"q": q})
      return result
  
  # POST请求，带请求体
  @app.post("/items/", response_model=Item, status_code=201)
  async def create_item(item: Item):
      # 这里可以添加保存逻辑
      return item
  
  # 错误处理
  @app.get("/error")
  async def trigger_error():
      raise HTTPException(status_code=404, detail="项目不存在")
  
  # 启动服务
  if __name__ == "__main__":
      uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
  ```

### 4. Bottle
- **特点**：单文件、轻量级、零依赖
- **适用场景**：小型应用、快速原型开发、嵌入式应用
- **依赖**：`pip install bottle`
- **快速示例**：
  ```python
  from bottle import route, run, template, request, response
  
  # 简单路由
  @route('/hello/<name>')
  def index(name):
      return template('<b>Hello {{name}}</b>!', name=name)
  
  # 获取请求参数
  @route('/form', method='POST')
  def submit_form():
      name = request.forms.get('name')
      return f'提交的名称: {name}'
  
  # 返回JSON
  @route('/json')
  def return_json():
      response.content_type = 'application/json'
      return {"status": "success", "message": "Hello World"}
  
  # 启动服务
  run(host='localhost', port=8080, debug=True)
  ```

### 5. Tornado
- **特点**：异步、高性能、非阻塞I/O
- **适用场景**：实时应用、WebSocket服务、高并发应用
- **依赖**：`pip install tornado`
- **快速示例**：
  ```python
  import tornado.ioloop
  import tornado.web
  import tornado.websocket
  
  # 普通请求处理器
  class MainHandler(tornado.web.RequestHandler):
      def get(self):
          self.write("Hello, world")
      
      def post(self):
          data = self.get_argument("data")
          self.write({"received": data})
  
  # WebSocket处理器
  class WebSocketHandler(tornado.websocket.WebSocketHandler):
      clients = set()
      
      def open(self):
          self.clients.add(self)
          print("新客户端连接")
      
      def on_message(self, message):
          print(f"收到消息: {message}")
          # 广播消息给所有客户端
          for client in self.clients:
              client.write_message(message)
      
      def on_close(self):
          self.clients.remove(self)
          print("客户端断开连接")
  
  # 应用路由
  def make_app():
      return tornado.web.Application([
          (r"/", MainHandler),
          (r"/ws", WebSocketHandler),
      ])
  
  # 启动服务
  if __name__ == "__main__":
      app = make_app()
      app.listen(8888)
      print("服务启动在 http://localhost:8888")
      tornado.ioloop.IOLoop.current().start()
  ```

## 常见面试问题

1. **Flask和Django的区别是什么？**
   - Flask是轻量级框架，Django是全功能框架
   - Flask需要手动添加扩展，Django内置许多功能
   - Flask更灵活，Django约定大于配置
   - Flask适合小型项目，Django适合大型项目

2. **什么是ORM？Python中有哪些ORM框架？**
   - ORM（对象关系映射）将数据库表映射到编程语言的对象
   - Django ORM：Django的内置ORM
   - SQLAlchemy：独立的ORM框架，功能强大
   - Peewee：轻量级ORM框架
   - Tortoise ORM：异步ORM框架，适合FastAPI等异步框架

3. **什么是WSGI、ASGI和uWSGI？**
   - WSGI（Web Server Gateway Interface）：Python Web服务器和Web应用之间的标准接口
   - ASGI（Asynchronous Server Gateway Interface）：WSGI的异步扩展，支持异步应用
   - uWSGI：实现了WSGI和uwsgi协议的Web服务器

4. **FastAPI相比其他框架的优势是什么？**
   - 基于Python类型提示自动生成API文档
   - 异步支持，性能高
   - 自动数据验证
   - 类型安全
   - 开发效率高

5. **如何处理Python Web应用的安全问题？**
   - 使用HTTPS
   - 防止SQL注入：使用ORM或参数化查询
   - 防止XSS攻击：转义输出内容
   - 防止CSRF攻击：使用CSRF令牌
   - 密码加密：使用bcrypt等算法
   - 认证和授权：使用JWT或OAuth

## 最佳实践

1. **项目结构组织**：
   - 按功能模块组织代码
   - 分离关注点：视图、模型、业务逻辑
   - 使用蓝图或应用工厂模式组织Flask项目

2. **配置管理**：
   - 使用环境变量存储敏感配置
   - 区分开发、测试和生产环境配置
   - 使用配置文件（如YAML、JSON）管理非敏感配置

3. **数据库设计**：
   - 合理设计数据模型和关系
   - 使用数据库迁移工具管理模式变更（如Alembic、Django migrations）
   - 为频繁查询的字段添加索引

4. **API设计**：
   - 遵循RESTful API设计原则
   - 使用适当的HTTP状态码
   - 提供清晰的错误信息
   - 版本化API

5. **中间件使用**：
   - 日志记录
   - 性能监控
   - 认证和授权
   - 请求验证

6. **测试策略**：
   - 单元测试：测试单个函数或类
   - 集成测试：测试组件间的交互
   - 端到端测试：测试完整的用户流程
   - 使用测试数据库避免影响生产数据

7. **部署优化**：
   - 使用WSGI/ASGI服务器（如Gunicorn、Uvicorn）
   - 配置反向代理（如Nginx）
   - 启用缓存
   - 使用容器化技术（如Docker）
   - 考虑使用负载均衡和水平扩展

## 快速入门提示

- 从Flask开始学习，理解Web框架的基本概念
- 学习HTTP协议基础知识
- 掌握ORM的使用，理解数据库交互
- 学习RESTful API设计原则
- 练习使用模板引擎（如Jinja2）
- 学习如何处理表单数据和文件上传
- 了解会话管理和认证机制
- 尝试构建一个小型但完整的Web应用
- 学习如何调试和测试Web应用
- 了解部署和性能优化的基本概念