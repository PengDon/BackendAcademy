# Go后端技术栈复习

## 目录结构说明

```
go/
├── core-concepts/         # Go核心概念
│   ├── syntax/            # 语法基础
│   ├── goroutines/        # 协程
│   ├── channels/          # 通道
│   └── error-handling/    # 错误处理
├── web-frameworks/        # Web框架
│   ├── gin/               # Gin框架
│   ├── echo/              # Echo框架
│   └── fiber/             # Fiber框架
├── databases/             # 数据库
│   ├── sql/               # SQL数据库
│   └── nosql/             # NoSQL数据库
├── micro-services/        # 微服务架构
├── design-patterns/       # 设计模式
├── tools/                 # 开发工具
└── performance/           # 性能优化
```

## 核心知识点

### Go核心概念
- **语法基础**: 变量声明、类型系统、控制流、函数、接口
- **协程(Goroutines)**: 轻量级线程、并发模型
- **通道(Channels)**: 数据通信、同步机制
- **错误处理**: 错误返回、错误类型、错误包装

### Web框架
- **Gin**: 路由、中间件、参数绑定、验证器
- **Echo**: 简洁API、中间件链、上下文管理
- **Fiber**: Express风格、高性能、路由系统

### 数据库
- **SQL**: 数据库连接、查询构建、事务处理
- **NoSQL**: MongoDB、Redis操作

### 微服务
- **服务发现**: etcd、Consul集成
- **API网关**: 路由转发、负载均衡
- **配置中心**: 集中配置管理

### 设计模式
- **Go特有的设计模式**: 工厂模式、单例模式、装饰器模式
- **并发模式**: 工作池、扇入扇出模式

### 性能优化
- **内存管理**: 垃圾回收、内存分配策略
- **并发优化**: 锁竞争、性能调优
- **HTTP性能**: 连接池、缓存策略

### 开发工具
- **Go Modules**: 依赖管理
- **测试**: 单元测试、基准测试
- **部署**: Docker、Kubernetes集成

## 学习建议

1. 理解Go的并发模型是关键
2. 掌握Go的错误处理哲学
3. 学习Go的接口设计和组合模式
4. 通过实战项目巩固知识点