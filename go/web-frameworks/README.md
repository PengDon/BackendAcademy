# Go Web框架知识点

## 核心概念速查

### 1. 框架选择概览
- **Gin**：高性能、轻量级Web框架，路由功能强大，中间件丰富
- **Echo**：高性能、极简Web框架，API简洁，支持路由组
- **Fiber**：受Express启发的Go Web框架，熟悉的API设计，性能优秀
- **Beego**：全功能MVC框架，内置ORM、缓存、日志等组件
- **Revel**：全栈Web框架，包含热重载、代码生成等开发功能

### 2. Gin框架
- **特点**：
  - 高性能HTTP路由
  - 中间件支持
  - 错误管理
  - 数据绑定和验证
  - JSON/XML渲染
- **快速示例**：
  ```go
  package main
  
  import (
      "net/http"
      "github.com/gin-gonic/gin"
  )
  
  func main() {
      // 创建默认的路由引擎
      r := gin.Default()
      
      // 定义路由
      r.GET("/ping", func(c *gin.Context) {
          c.JSON(http.StatusOK, gin.H{
              "message": "pong",
          })
      })
      
      // 路由组
      api := r.Group("/api")
      {
          api.GET("/users", getUsers)
          api.POST("/users", createUser)
          api.GET("/users/:id", getUser)
      }
      
      // 中间件
      r.Use(gin.Logger())
      r.Use(gin.Recovery())
      
      // 启动服务器
      r.Run(":8080")
  }
  
  func getUsers(c *gin.Context) {
      c.JSON(http.StatusOK, gin.H{
          "users": []string{"user1", "user2"},
      })
  }
  
  func createUser(c *gin.Context) {
      // 处理POST请求
      c.JSON(http.StatusCreated, gin.H{
          "message": "User created",
      })
  }
  
  func getUser(c *gin.Context) {
      id := c.Param("id")
      c.JSON(http.StatusOK, gin.H{
          "user": id,
      })
  }
  ```

### 3. Echo框架
- **特点**：
  - 极简高性能API
  - 路由组和中间件
  - 数据绑定和验证
  - 静态文件服务
  - WebSocket支持
- **快速示例**：
  ```go
  package main
  
  import (
      "net/http"
      "github.com/labstack/echo/v4"
      "github.com/labstack/echo/v4/middleware"
  )
  
  func main() {
      // 创建Echo实例
      e := echo.New()
      
      // 中间件
      e.Use(middleware.Logger())
      e.Use(middleware.Recover())
      
      // 定义路由
      e.GET("/", func(c echo.Context) error {
          return c.String(http.StatusOK, "Hello, World!")
      })
      
      // 路由组
      g := e.Group("/api")
      {
          g.GET("/users", getUsers)
          g.POST("/users", createUser)
      }
      
      // 启动服务器
      e.Logger.Fatal(e.Start(":8080"))
  }
  
  func getUsers(c echo.Context) error {
      return c.JSON(http.StatusOK, map[string]interface{}{
          "users": []string{"user1", "user2"},
      })
  }
  
  func createUser(c echo.Context) error {
      return c.JSON(http.StatusCreated, map[string]interface{}{
          "message": "User created",
      })
  }
  ```

### 4. Fiber框架
- **特点**：
  - Express风格API
  - 零内存分配路由
  - 中间件支持
  - WebSocket支持
  - 静态文件服务
- **快速示例**：
  ```go
  package main
  
  import (
      "github.com/gofiber/fiber/v2"
      "github.com/gofiber/fiber/v2/middleware/logger"
      "github.com/gofiber/fiber/v2/middleware/recover"
  )
  
  func main() {
      // 创建Fiber应用
      app := fiber.New()
      
      // 中间件
      app.Use(logger.New())
      app.Use(recover.New())
      
      // 定义路由
      app.Get("/", func(c *fiber.Ctx) error {
          return c.SendString("Hello, World!")
      })
      
      // 路由组
      api := app.Group("/api")
      {
          api.Get("/users", getUsers)
          api.Post("/users", createUser)
      }
      
      // 启动服务器
      app.Listen(":8080")
  }
  
  func getUsers(c *fiber.Ctx) error {
      return c.JSON(fiber.Map{
          "users": []string{"user1", "user2"},
      })
  }
  
  func createUser(c *fiber.Ctx) error {
      return c.JSON(fiber.Map{
          "message": "User created",
      })
  }
  ```

### 5. 中间件
- **概念**：在请求处理前后执行的函数
- **常见中间件类型**：
  - 日志记录
  - 恢复处理
  - 认证授权
  - CORS
  - 压缩
  - 限流
- **自定义中间件示例**：
  ```go
  // Gin中间件
  func authMiddleware() gin.HandlerFunc {
      return func(c *gin.Context) {
          token := c.GetHeader("Authorization")
          if token == "" {
              c.JSON(http.StatusUnauthorized, gin.H{"error": "未授权"})
              c.Abort()
              return
          }
          c.Next()
      }
  }
  
  // 在路由中使用
  r.Use(authMiddleware())
  ```

### 6. 数据库集成
- **常见ORM**：
  - GORM：全功能ORM，支持多种数据库
  - SQLx：轻量级扩展，提供更方便的SQL使用
  - Beego ORM：Beego框架内置ORM
- **GORM示例**：
  ```go
  package main
  
  import (
      "gorm.io/gorm"
      "gorm.io/driver/sqlite"
  )
  
  // 定义模型
  type User struct {
      ID   uint   `gorm:"primaryKey"`
      Name string
      Age  int
  }
  
  func main() {
      // 连接数据库
      db, err := gorm.Open(sqlite.Open("test.db"), &gorm.Config{})
      if err != nil {
          panic("连接数据库失败")
      }
      
      // 自动迁移
      db.AutoMigrate(&User{})
      
      // 创建记录
      user := User{Name: "Alice", Age: 30}
      db.Create(&user)
      
      // 查询
      var result User
      db.First(&result, 1) // 查询ID为1的用户
  }
  ```

## 常见面试问题

1. **Gin和Echo的区别？**
   - API设计：Echo更简洁，Gin功能更多
   - 性能：两者都很快，但Echo在某些场景下略快
   - 中间件：Gin的中间件生态更丰富
   - 社区：Gin的社区更大，使用更广泛

2. **Go Web框架的性能为什么通常很高？**
   - Go的并发模型（goroutine）
   - 高效的HTTP路由器实现（通常基于Radix树）
   - 零内存分配设计
   - 静态类型和编译型语言的优势

3. **什么是中间件链？**
   - 一系列按顺序执行的中间件函数
   - 每个中间件可以执行前置操作、调用下一个中间件、执行后置操作
   - 常用于实现认证、日志、错误处理等横切关注点

4. **如何处理请求参数？**
   - URL路径参数：`c.Param("id")`
   - 查询参数：`c.Query("name")`
   - 表单数据：`c.PostForm("email")`
   - JSON数据：绑定到结构体

5. **如何实现WebSocket？**
   - Gin：使用github.com/gorilla/websocket
   - Echo：内置支持
   - Fiber：使用github.com/gofiber/websocket

## 最佳实践

1. **路由组织**：使用路由组按功能模块组织API
2. **中间件复用**：将通用功能抽取为中间件
3. **错误处理**：实现统一的错误处理中间件
4. **请求验证**：使用结构体标签验证请求数据
5. **依赖注入**：通过函数参数或上下文传递依赖
6. **测试**：为路由和处理器编写单元测试
7. **配置管理**：使用环境变量或配置文件管理配置
8. **日志记录**：记录请求/响应信息和错误

## 快速入门提示

- 选择适合项目的框架（小型项目可选Gin/Echo，大型项目可考虑Beego）
- 学习基本的路由定义和处理器编写
- 掌握中间件的使用和自定义
- 了解数据库集成方法
- 练习构建RESTful API
- 学习WebSocket实时通信实现