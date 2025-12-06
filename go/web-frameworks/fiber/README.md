# Fiber框架详解

## 核心概念速查

### 1. Fiber框架概述
- **全称**：Fiber
- **类型**：受Express启发的高性能Web框架
- **创建者**：Fenny和社区贡献者
- **GitHub**：[https://github.com/gofiber/fiber](https://github.com/gofiber/fiber)
- **特性**：
  - **极速性能**：基于Fasthttp构建，性能优异
  - **低内存占用**：零内存分配理念
  - **Express风格API**：熟悉且易于使用的API设计
  - **中间件支持**：丰富的中间件生态系统
  - **多样化路由**：支持路由参数、通配符、路由组等
  - **WebSocket支持**：内置WebSocket支持

### 2. Fiber核心特性
- **极速路由**：基于压缩前缀树的路由算法
- **零内存分配**：避免不必要的内存分配以提高性能
- **多样中间件**：提供丰富内置中间件
- **快速开发**：简洁的API加速开发过程
- **可扩展性**：支持自定义中间件和插件
- **多样化模板引擎**：支持多种模板引擎

### 3. Fiber项目结构
```go
// 典型的Fiber项目结构
my-fiber-app/
    main.go                 // 应用入口
    go.mod                  // Go模块定义
    handlers/               // 处理函数
        user.go
        product.go
    models/                 // 数据模型
        user.go
        product.go
    middleware/             // 自定义中间件
        auth.go
        logging.go
    utils/                  // 工具函数
        helpers.go
    config/                 // 配置文件
        config.go
    templates/              // 模板文件
        index.html
        layout.html
```

### 4. Fiber核心组件详解

#### 基本应用和路由
```go
package main

import (
    "log"
    "github.com/gofiber/fiber/v2"
    "github.com/gofiber/fiber/v2/middleware/logger"
    "github.com/gofiber/fiber/v2/middleware/recover"
)

// 数据模型
type User struct {
    ID    int    `json:"id"`
    Name  string `json:"name" validate:"required"`
    Email string `json:"email" validate:"required,email"`
}

type Response struct {
    Success bool        `json:"success"`
    Message string      `json:"message"`
    Data    interface{} `json:"data,omitempty"`
}

func main() {
    // 创建Fiber应用实例
    app := fiber.New(fiber.Config{
        Prefork:       false, // 生产环境可启用
        CaseSensitive: true,
        StrictRouting: true,
        ServerHeader:  "Fiber",
        AppName:       "My Fiber App v1.0.0",
    })
    
    // 中间件
    app.Use(logger.New())
    app.Use(recover.New())
    
    // 基本路由
    app.Get("/", func(c *fiber.Ctx) error {
        return c.JSON(Response{
            Success: true,
            Message: "Welcome to Fiber!",
        })
    })
    
    // RESTful路由
    app.Get("/users/:id", getUser)
    app.Post("/users", createUser)
    app.Put("/users/:id", updateUser)
    app.Delete("/users/:id", deleteUser)
    
    // 路由组
    api := app.Group("/api/v1", func(c *fiber.Ctx) error {
        c.Set("Version", "v1")
        return c.Next()
    })
    
    api.Get("/health", healthCheck)
    api.Get("/users", getAllUsers)
    
    // 静态文件服务
    app.Static("/public", "./public")
    
    // 启动服务器
    log.Fatal(app.Listen(":3000"))
}

// 处理函数
func healthCheck(c *fiber.Ctx) error {
    return c.JSON(fiber.Map{
        "status":    "healthy",
        "timestamp": fiber.Now().Format("2006-01-02T15:04:05Z07:00"),
    })
}

func getUser(c *fiber.Ctx) error {
    id := c.Params("id")
    
    // 实际应用中这里应该是数据库查询
    user := User{
        ID:    1,
        Name:  "John Doe",
        Email: "john@example.com",
    }
    
    return c.JSON(Response{
        Success: true,
        Data:    user,
    })
}

func createUser(c *fiber.Ctx) error {
    user := new(User)
    
    // 解析请求体
    if err := c.BodyParser(user); err != nil {
        return c.Status(fiber.StatusBadRequest).JSON(Response{
            Success: false,
            Message: "Invalid request body",
        })
    }
    
    // 验证数据（简化示例）
    if user.Name == "" || user.Email == "" {
        return c.Status(fiber.StatusBadRequest).JSON(Response{
            Success: false,
            Message: "Name and email are required",
        })
    }
    
    // 实际应用中这里应该是数据库保存
    user.ID = 1
    
    return c.Status(fiber.StatusCreated).JSON(Response{
        Success: true,
        Message: "User created successfully",
        Data:    user,
    })
}

func updateUser(c *fiber.Ctx) error {
    id := c.Params("id")
    
    user := new(User)
    if err := c.BodyParser(user); err != nil {
        return c.Status(fiber.StatusBadRequest).JSON(Response{
            Success: false,
            Message: "Invalid request body",
        })
    }
    
    // 实际应用中这里应该是数据库更新
    user.ID, _ = fiber.Atoi(id)
    
    return c.JSON(Response{
        Success: true,
        Message: "User updated successfully",
        Data:    user,
    })
}

func deleteUser(c *fiber.Ctx) error {
    id := c.Params("id")
    // 实际应用中这里应该是数据库删除
    
    return c.JSON(Response{
        Success: true,
        Message: "User deleted successfully",
        Data:    fiber.Map{"id": id},
    })
}

func getAllUsers(c *fiber.Ctx) error {
    // 实际应用中这里应该是数据库查询
    users := []User{
        {ID: 1, Name: "John Doe", Email: "john@example.com"},
        {ID: 2, Name: "Jane Smith", Email: "jane@example.com"},
    }
    
    return c.JSON(Response{
        Success: true,
        Data:    users,
    })
}
```

#### 中间件系统
```go
// 自定义中间件示例
package main

import (
    "fmt"
    "log"
    "time"
    "github.com/gofiber/fiber/v2"
)

// 请求日志中间件
func RequestLogger() fiber.Handler {
    return func(c *fiber.Ctx) error {
        start := time.Now()
        
        // 处理请求
        err := c.Next()
        
        // 记录日志
        log.Printf("[%s] %s %s %d %v",
            start.Format("2006-01-02 15:04:05"),
            c.Method(),
            c.Path(),
            c.Response().StatusCode(),
            time.Since(start),
        )
        
        return err
    }
}

// 认证中间件
func AuthMiddleware() fiber.Handler {
    return func(c *fiber.Ctx) error {
        // 从Header获取认证信息
        auth := c.Get("Authorization")
        if auth == "" {
            return c.Status(fiber.StatusUnauthorized).JSON(fiber.Map{
                "error": "Missing authorization header",
            })
        }
        
        // 验证Token（这里简化处理）
        if auth != "Bearer valid-token" {
            return c.Status(fiber.StatusUnauthorized).JSON(fiber.Map{
                "error": "Invalid token",
            })
        }
        
        // 将用户信息存储到Locals中
        c.Locals("user_id", 123)
        
        return c.Next()
    }
}

// 错误处理中间件
func ErrorMiddleware() fiber.Handler {
    return func(c *fiber.Ctx) error {
        err := c.Next()
        if err != nil {
            // 记录错误日志
            log.Printf("Error occurred: %v", err)
            
            // 返回统一错误格式
            code := fiber.StatusInternalServerError
            if e, ok := err.(*fiber.Error); ok {
                code = e.Code
            }
            
            return c.Status(code).JSON(fiber.Map{
                "error": "Internal server error",
            })
        }
        return nil
    }
}

// 使用中间件
func main() {
    app := fiber.New()
    
    // 全局中间件
    app.Use(RequestLogger())
    app.Use(ErrorMiddleware())
    
    // 路由级别中间件
    app.Get("/protected", AuthMiddleware(), func(c *fiber.Ctx) error {
        userID := c.Locals("user_id")
        return c.JSON(fiber.Map{
            "message": "Protected route accessed",
            "user_id": userID,
        })
    })
    
    log.Fatal(app.Listen(":3000"))
}
```

#### 模板渲染
```go
// 模板渲染示例
package main

import (
    "log"
    "github.com/gofiber/fiber/v2"
    "github.com/gofiber/template/html"
)

func main() {
    // 创建模板引擎
    engine := html.New("./views", ".html")
    
    app := fiber.New(fiber.Config{
        Views: engine,
    })
    
    app.Get("/", func(c *fiber.Ctx) error {
        data := fiber.Map{
            "Title":   "Home Page",
            "Message": "Welcome to Fiber Framework",
        }
        return c.Render("index", data)
    })
    
    app.Get("/users", func(c *fiber.Ctx) error {
        users := []fiber.Map{
            {"ID": 1, "Name": "John Doe", "Email": "john@example.com"},
            {"ID": 2, "Name": "Jane Smith", "Email": "jane@example.com"},
        }
        
        data := fiber.Map{
            "Title": "Users",
            "Users": users,
        }
        return c.Render("users", data)
    })
    
    log.Fatal(app.Listen(":3000"))
}
```

## 常见面试问题

### 1. Fiber和Echo框架有什么区别？
答：Fiber和Echo都是优秀的Go Web框架，主要区别如下：

```go
// Fiber的特点：
// 1. 受Express启发，API设计类似Express.js
// 2. 基于Fasthttp，性能更高
// 3. 零内存分配理念
// 4. 更加现代化的设计

// Echo的特点：
// 1. 基于原生net/http
// 2. 更加稳定和成熟
// 3. 社区更大
// 4. API设计略有不同

// 性能对比示例
// Fiber路由处理
func fiberHandler(c *fiber.Ctx) error {
    return c.JSON(fiber.Map{"framework": "fiber"})
}

// Echo路由处理
func echoHandler(c echo.Context) error {
    return c.JSON(http.StatusOK, map[string]string{"framework": "echo"})
}
```

### 2. Fiber如何处理请求验证？
答：Fiber通过BodyParser和第三方验证库处理请求验证：

```go
import (
    "github.com/go-playground/validator/v10"
    "github.com/gofiber/fiber/v2"
)

// 自定义验证器
type CustomValidator struct {
    validator *validator.Validate
}

func (cv *CustomValidator) Validate(i interface{}) error {
    return cv.validator.Struct(i)
}

// 数据模型
type User struct {
    Name     string `json:"name" validate:"required,min=2,max=50"`
    Email    string `json:"email" validate:"required,email"`
    Age      int    `json:"age" validate:"required,gte=0,lte=130"`
    Password string `json:"password" validate:"required,min=8"`
}

// 验证中间件
func ValidateStruct(schema interface{}) fiber.Handler {
    return func(c *fiber.Ctx) error {
        if err := c.BodyParser(schema); err != nil {
            return c.Status(fiber.StatusBadRequest).JSON(fiber.Map{
                "error": "Cannot parse JSON",
            })
        }
        
        validate := validator.New()
        if err := validate.Struct(schema); err != nil {
            return c.Status(fiber.StatusBadRequest).JSON(fiber.Map{
                "error": err.Error(),
            })
        }
        
        return c.Next()
    }
}

// 使用示例
func main() {
    app := fiber.New()
    
    app.Post("/users", ValidateStruct(&User{}), func(c *fiber.Ctx) error {
        user := new(User)
        c.BodyParser(user) // 已经验证过了
        
        return c.Status(fiber.StatusCreated).JSON(user)
    })
    
    log.Fatal(app.Listen(":3000"))
}
```

### 3. Fiber如何实现中间件链？
答：Fiber通过Next()函数实现中间件链：

```go
// 中间件链的工作原理
func Middleware1() fiber.Handler {
    return func(c *fiber.Ctx) error {
        // 前置处理
        fmt.Println("Middleware1 - Before")
        
        // 调用下一个中间件或处理函数
        err := c.Next()
        
        // 后置处理
        fmt.Println("Middleware1 - After")
        
        return err
    }
}

func Middleware2() fiber.Handler {
    return func(c *fiber.Ctx) error {
        // 前置处理
        fmt.Println("Middleware2 - Before")
        
        // 调用下一个中间件或处理函数
        err := c.Next()
        
        // 后置处理
        fmt.Println("Middleware2 - After")
        
        return err
    }
}

func Handler(c *fiber.Ctx) error {
    fmt.Println("Handler")
    return c.SendString("Hello, World!")
}

// 使用示例
func main() {
    app := fiber.New()
    
    // 中间件按顺序执行
    app.Use(Middleware1())
    app.Use(Middleware2())
    app.Get("/", Handler)
    
    // 执行顺序：
    // Middleware1 - Before
    // Middleware2 - Before
    // Handler
    // Middleware2 - After
    // Middleware1 - After
    
    log.Fatal(app.Listen(":3000"))
}
```

### 4. Fiber如何处理错误？
答：Fiber提供多种错误处理机制：

```go
import (
    "errors"
    "github.com/gofiber/fiber/v2"
)

// 自定义错误类型
type CustomError struct {
    Code    int
    Message string
}

func (ce CustomError) Error() string {
    return ce.Message
}

// 全局错误处理器
func CustomErrorHandler(c *fiber.Ctx, err error) error {
    // 默认错误代码和消息
    code := fiber.StatusInternalServerError
    message := "Internal Server Error"
    
    // 处理Fiber内置错误
    if e, ok := err.(*fiber.Error); ok {
        code = e.Code
        message = e.Message
    }
    
    // 处理自定义错误
    if ce, ok := err.(CustomError); ok {
        code = ce.Code
        message = ce.Message
    }
    
    // 发送JSON响应
    return c.Status(code).JSON(fiber.Map{
        "error": message,
    })
}

// 使用示例
func main() {
    app := fiber.New(fiber.Config{
        ErrorHandler: CustomErrorHandler,
    })
    
    app.Get("/error", func(c *fiber.Ctx) error {
        // 返回HTTP错误
        return fiber.NewError(fiber.StatusBadRequest, "Bad Request")
    })
    
    app.Get("/custom-error", func(c *fiber.Ctx) error {
        // 返回自定义错误
        return CustomError{
            Code:    400,
            Message: "Custom Error Message",
        }
    })
    
    log.Fatal(app.Listen(":3000"))
}
```

### 5. Fiber如何实现路由组和版本控制？
答：Fiber通过路由组实现版本控制：

```go
func main() {
    app := fiber.New()
    
    // API v1路由组
    v1 := app.Group("/api/v1")
    v1.Get("/users", getUsersV1)
    v1.Post("/users", createUserV1)
    v1.Get("/users/:id", getUserV1)
    
    // API v2路由组
    v2 := app.Group("/api/v2")
    v2.Get("/users", getUsersV2)
    v2.Post("/users", createUserV2)
    v2.Get("/users/:id", getUserV2)
    v2.Put("/users/:id", updateUserV2)
    
    // 带中间件的路由组
    admin := app.Group("/admin", AuthMiddleware())
    admin.Get("/dashboard", adminDashboard)
    admin.Get("/users", adminUsers)
    
    log.Fatal(app.Listen(":3000"))
}

func getUsersV1(c *fiber.Ctx) error {
    return c.JSON(fiber.Map{"version": "v1", "data": "users"})
}

func getUsersV2(c *fiber.Ctx) error {
    return c.JSON(fiber.Map{
        "version": "v2",
        "data": []fiber.Map{
            {"id": 1, "name": "John"},
            {"id": 2, "name": "Jane"},
        },
    })
}
```

## 最佳实践

### 1. 项目结构优化
```go
// 推荐的Fiber项目结构
my-fiber-app/
    cmd/                    // 应用入口
        server/
            main.go
    internal/               // 私有应用代码
        handler/            // HTTP处理函数
            user_handler.go
            auth_handler.go
        service/            // 业务逻辑
            user_service.go
            auth_service.go
        repository/         // 数据访问层
            user_repo.go
        model/              // 数据模型
            user.go
        middleware/         // 自定义中间件
            auth_middleware.go
            logging_middleware.go
    pkg/                    // 可复用的公共代码
        utils/
            password_utils.go
        config/
            config.go
    configs/                // 配置文件
        config.yaml
    views/                  // 模板文件
        layouts/
            main.html
        pages/
            index.html
            users.html
    public/                 // 静态文件
        css/
        js/
        images/
    docs/                   // 文档
    scripts/                // 脚本
    go.mod
    go.sum
```

### 2. 配置管理
```go
// 配置管理示例
package config

import (
    "os"
    "strconv"
)

type Config struct {
    ServerPort     int
    DatabaseURL    string
    JWTSecret      string
    Debug          bool
}

func Load() *Config {
    port, _ := strconv.Atoi(getEnv("PORT", "3000"))
    
    return &Config{
        ServerPort:     port,
        DatabaseURL:    getEnv("DATABASE_URL", "sqlite3://db.sqlite"),
        JWTSecret:      getEnv("JWT_SECRET", "secret"),
        Debug:          getEnvAsBool("DEBUG", false),
    }
}

func getEnv(key, defaultValue string) string {
    if value := os.Getenv(key); value != "" {
        return value
    }
    return defaultValue
}

func getEnvAsBool(key string, defaultValue bool) bool {
    if value := os.Getenv(key); value != "" {
        if boolValue, err := strconv.ParseBool(value); err == nil {
            return boolValue
        }
    }
    return defaultValue
}
```

### 3. 数据库集成
```go
// 数据库集成示例
package repository

import (
    "database/sql"
    "github.com/jmoiron/sqlx"
    _ "github.com/lib/pq"  // PostgreSQL driver
)

type User struct {
    ID    int    `db:"id" json:"id"`
    Name  string `db:"name" json:"name"`
    Email string `db:"email" json:"email"`
}

type UserRepository struct {
    db *sqlx.DB
}

func NewUserRepository(db *sqlx.DB) *UserRepository {
    return &UserRepository{db: db}
}

func (r *UserRepository) GetAll() ([]User, error) {
    var users []User
    err := r.db.Select(&users, "SELECT id, name, email FROM users")
    return users, err
}

func (r *UserRepository) GetByID(id int) (*User, error) {
    var user User
    err := r.db.Get(&user, "SELECT id, name, email FROM users WHERE id = $1", id)
    if err != nil {
        return nil, err
    }
    return &user, nil
}

func (r *UserRepository) Create(user *User) error {
    stmt, err := r.db.Prepare("INSERT INTO users (name, email) VALUES ($1, $2) RETURNING id")
    if err != nil {
        return err
    }
    defer stmt.Close()
    
    return stmt.QueryRow(user.Name, user.Email).Scan(&user.ID)
}

func (r *UserRepository) Update(user *User) error {
    _, err := r.db.Exec("UPDATE users SET name = $1, email = $2 WHERE id = $3",
        user.Name, user.Email, user.ID)
    return err
}

func (r *UserRepository) Delete(id int) error {
    _, err := r.db.Exec("DELETE FROM users WHERE id = $1", id)
    return err
}
```

### 4. 日志和监控
```go
// 日志和监控最佳实践
package main

import (
    "github.com/gofiber/fiber/v2"
    "github.com/gofiber/fiber/v2/middleware/logger"
    "go.uber.org/zap"
)

func main() {
    // 使用zap日志库
    logger, _ := zap.NewProduction()
    defer logger.Sync()
    
    app := fiber.New()
    
    // 自定义日志中间件
    app.Use(LoggerMiddleware(logger))
    
    // 使用标准中间件
    app.Use(logger.New())
    app.Use(recover.New())
    
    // 健康检查端点
    app.Get("/health", func(c *fiber.Ctx) error {
        return c.JSON(fiber.Map{"status": "OK"})
    })
    
    log.Fatal(app.Listen(":3000"))
}

func LoggerMiddleware(logger *zap.Logger) fiber.Handler {
    return func(c *fiber.Ctx) error {
        start := time.Now()
        
        // 处理请求
        err := c.Next()
        
        // 记录日志
        logger.Info("Request",
            zap.String("method", c.Method()),
            zap.String("path", c.Path()),
            zap.Int("status", c.Response().StatusCode()),
            zap.Duration("latency", time.Since(start)),
            zap.String("user-agent", string(c.Request().Header.UserAgent())),
            zap.String("remote-ip", c.IP()),
        )
        
        return err
    }
}
```

### 5. 安全性最佳实践
```go
// 安全性最佳实践
package main

import (
    "github.com/gofiber/fiber/v2"
    "github.com/gofiber/fiber/v2/middleware/cors"
    "github.com/gofiber/fiber/v2/middleware/limiter"
)

func main() {
    app := fiber.New()
    
    // CORS配置
    app.Use(cors.New(cors.Config{
        AllowOrigins: "*",
        AllowHeaders: "Origin, Content-Type, Accept",
        AllowMethods: "GET, POST, PUT, DELETE",
    }))
    
    // 速率限制
    app.Use(limiter.New(limiter.Config{
        Max:        20, // 每分钟最多20个请求
        Expiration: 1 * time.Minute,
    }))
    
    // 安全头
    app.Use(func(c *fiber.Ctx) error {
        c.Set("X-Content-Type-Options", "nosniff")
        c.Set("X-Frame-Options", "DENY")
        c.Set("X-XSS-Protection", "1; mode=block")
        return c.Next()
    })
    
    log.Fatal(app.Listen(":3000"))
}
```

## 快速入门提示

1. **环境搭建**：
   ```bash
   # 初始化Go模块
   go mod init my-fiber-app
   
   # 安装Fiber框架
   go get github.com/gofiber/fiber/v2
   
   # 安装中间件
   go get github.com/gofiber/fiber/v2/middleware/logger
   go get github.com/gofiber/fiber/v2/middleware/recover
   
   # 安装验证库
   go get github.com/go-playground/validator/v10
   ```

2. **第一个Fiber应用**：
   ```go
   package main
   
   import (
       "log"
       "github.com/gofiber/fiber/v2"
   )
   
   func main() {
       app := fiber.New()
       
       app.Get("/", func(c *fiber.Ctx) error {
           return c.SendString("Hello, Fiber!")
       })
       
       log.Fatal(app.Listen(":3000"))
   }
   ```

3. **常用中间件**：
   ```bash
   # 日志记录
   go get github.com/gofiber/fiber/v2/middleware/logger
   
   # 跨域支持
   go get github.com/gofiber/fiber/v2/middleware/cors
   
   # 限流
   go get github.com/gofiber/fiber/v2/middleware/limiter
   
   # 压缩
   go get github.com/gofiber/fiber/v2/middleware/compress
   ```

4. **学习路线**：
   - 理解Fiber基本概念和路由系统
   - 学习中间件机制和自定义中间件
   - 掌握数据绑定和验证
   - 实践数据库集成
   - 学习身份认证和授权
   - 了解部署和监控最佳实践

5. **推荐资源**：
   - Fiber官方文档：https://docs.gofiber.io/
   - Go语言官方教程
   - 《Go语言实战》
   - 《Go Web编程》