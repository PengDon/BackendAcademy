# Python后端技术栈复习

## 目录结构说明

```
python/
├── core-concepts/         # Python核心概念
│   ├── syntax/            # 语法基础
│   ├── oop/               # 面向对象编程
│   ├── data-structures/   # 数据结构
│   └── functional/        # 函数式编程
├── web-frameworks/        # Web框架
│   ├── django/            # Django框架
│   ├── flask/             # Flask框架
│   └── fastapi/           # FastAPI框架
├── data/                  # 数据处理
│   ├── orm/               # ORM框架
│   ├── database/          # 数据库交互
│   └── data-science/      # 数据科学工具
├── async/                 # 异步编程
├── micro-services/        # 微服务架构
├── design-patterns/       # 设计模式
├── deployment/            # 部署相关
└── testing/               # 测试技术
```

## 核心知识点

### Python核心概念
- **语法基础**: 变量类型、控制流、异常处理、模块与包
- **面向对象编程**: 类与对象、继承、多态、装饰器
- **数据结构**: 列表、字典、集合、元组、生成器
- **函数式编程**: 高阶函数、闭包、lambda表达式

### Web框架
- **Django**: MVC架构、ORM、中间件、admin后台
- **Flask**: 轻量级、蓝图、扩展系统、Werkzeug
- **FastAPI**: 异步支持、自动文档、依赖注入、类型提示

### 数据处理
- **ORM**: SQLAlchemy、Django ORM使用
- **数据库**: 连接池、事务管理、查询优化
- **数据科学**: Pandas、NumPy在后端的应用

### 异步编程
- **asyncio**: 事件循环、协程、任务
- **异步Web框架**: FastAPI、Starlette
- **异步数据库**: 异步ORM、异步连接

### 微服务
- **服务通信**: REST、gRPC、消息队列
- **容器化**: Docker、Docker Compose
- **API网关**: FastAPI网关、Kong集成

### 设计模式
- **Python特有的设计模式**: 单例模式、工厂模式、观察者模式
- **并发模式**: 线程池、进程池、异步模式

### 部署
- **WSGI/ASGI**: 应用服务器配置
- **CI/CD**: 持续集成、自动部署
- **监控**: 日志、性能监控

### 测试
- **单元测试**: unittest、pytest
- **集成测试**: API测试、数据库测试
- **测试自动化**: 测试覆盖率、Mock对象

## 学习建议

1. 掌握Python的动态特性和装饰器
2. 理解Python的GIL和并发模型
3. 学习异步编程提高性能
4. 通过实际项目练习各框架的使用