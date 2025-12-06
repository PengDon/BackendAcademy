# Go数据库操作知识点

## 核心概念速查

### 1. 标准库database/sql
- **特点**：提供统一的数据库访问接口，支持连接池管理
- **优势**：与特定数据库实现解耦，便于切换数据库
- **核心组件**：
  - `sql.DB`：数据库连接池管理器
  - `sql.Stmt`：预编译语句
  - `sql.Rows`：查询结果集
  - `sql.Row`：单行查询结果
- **快速示例**：
  ```go
  package main

  import (
      "database/sql"
      "fmt"
      "log"
      
      // 导入MySQL驱动（仅初始化，使用标准库接口）
      _ "github.com/go-sql-driver/mysql"
  )

  func main() {
      // 连接数据库
      dsn := "user:password@tcp(127.0.0.1:3306)/dbname"
      db, err := sql.Open("mysql", dsn)
      if err != nil {
          log.Fatal(err)
      }
      defer db.Close()
      
      // 验证连接
      if err := db.Ping(); err != nil {
          log.Fatal(err)
      }
      fmt.Println("数据库连接成功")
      
      // 创建表
      createTable := `CREATE TABLE IF NOT EXISTS users (
          id INT AUTO_INCREMENT PRIMARY KEY,
          name VARCHAR(50) NOT NULL,
          email VARCHAR(100) NOT NULL UNIQUE,
          created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
      )`
      if _, err := db.Exec(createTable); err != nil {
          log.Fatal(err)
      }
      
      // 插入数据
      result, err := db.Exec("INSERT INTO users (name, email) VALUES (?, ?)", "张三", "zhangsan@example.com")
      if err != nil {
          log.Fatal(err)
      }
      
      // 获取插入的ID
      id, err := result.LastInsertId()
      if err != nil {
          log.Fatal(err)
      }
      fmt.Printf("插入成功，ID: %d\n", id)
      
      // 查询单行
      var user struct {
          id    int
          name  string
          email string
      }
      err = db.QueryRow("SELECT id, name, email FROM users WHERE id = ?", id).Scan(&user.id, &user.name, &user.email)
      if err != nil {
          log.Fatal(err)
      }
      fmt.Printf("查询结果: ID=%d, 名称=%s, 邮箱=%s\n", user.id, user.name, user.email)
      
      // 查询多行
      rows, err := db.Query("SELECT id, name, email FROM users")
      if err != nil {
          log.Fatal(err)
      }
      defer rows.Close()
      
      for rows.Next() {
          var u struct {
              id    int
              name  string
              email string
          }
          if err := rows.Scan(&u.id, &u.name, &u.email); err != nil {
              log.Fatal(err)
          }
          fmt.Printf("用户: %+v\n", u)
      }
      
      if err := rows.Err(); err != nil {
          log.Fatal(err)
      }
  }
  ```

### 2. 预编译语句
- **特点**：提高性能，防止SQL注入
- **使用场景**：重复执行的SQL语句
- **快速示例**：
  ```go
  // 准备预编译语句
  stmt, err := db.Prepare("INSERT INTO users (name, email) VALUES (?, ?)")
  if err != nil {
      log.Fatal(err)
  }
  defer stmt.Close()
  
  // 多次执行
  users := []struct {
      name  string
      email string
  }{
      {"李四", "lisi@example.com"},
      {"王五", "wangwu@example.com"},
  }
  
  for _, user := range users {
      _, err := stmt.Exec(user.name, user.email)
      if err != nil {
          log.Fatal(err)
      }
  }
  ```

### 3. 事务
- **特点**：确保多个数据库操作作为一个整体执行（原子性）
- **关键字**：Begin, Commit, Rollback
- **快速示例**：
  ```go
  // 开始事务
  tx, err := db.Begin()
  if err != nil {
      log.Fatal(err)
  }
  
  // 定义回滚函数
  defer func() {
      if p := recover(); p != nil {
          tx.Rollback()
          panic(p) // 重新抛出panic
      } else if err != nil {
          tx.Rollback()
      } else {
          err = tx.Commit()
      }
  }()
  
  // 执行事务操作
  _, err = tx.Exec("UPDATE accounts SET balance = balance - ? WHERE id = ?", 100, 1)
  if err != nil {
      return // defer会回滚
  }
  
  _, err = tx.Exec("UPDATE accounts SET balance = balance + ? WHERE id = ?", 100, 2)
  if err != nil {
      return // defer会回滚
  }
  
  // 如果没有错误，defer中的tx.Commit()将执行
  fmt.Println("事务成功提交")
  ```

### 4. GORM
- **特点**：全功能ORM库，支持关联、迁移、钩子等
- **优势**：提供丰富的API，简化数据库操作
- **安装**：`go get -u gorm.io/gorm && go get -u gorm.io/driver/mysql`
- **快速示例**：
  ```go
  package main

  import (
      "fmt"
      "time"
      
      "gorm.io/driver/mysql"
      "gorm.io/gorm"
  )

  // 定义模型
  type User struct {
      ID        uint      `gorm:"primaryKey"`
      Name      string    `gorm:"size:50;not null"`
      Email     string    `gorm:"size:100;not null;uniqueIndex"`
      CreatedAt time.Time
      UpdatedAt time.Time
  }

  func main() {
      // 连接数据库
      dsn := "user:password@tcp(127.0.0.1:3306)/dbname?charset=utf8mb4&parseTime=True&loc=Local"
      db, err := gorm.Open(mysql.Open(dsn), &gorm.Config{})
      if err != nil {
          panic("连接数据库失败")
      }
      
      // 自动迁移表结构
      db.AutoMigrate(&User{})
      
      // 创建记录
      user := User{Name: "张三", Email: "zhangsan@example.com"}
      result := db.Create(&user)
      fmt.Printf("创建记录ID: %d, 错误: %v\n", user.ID, result.Error)
      
      // 查询单个记录
      var foundUser User
      db.First(&foundUser, user.ID) // 通过主键查找
      fmt.Printf("查询结果: %+v\n", foundUser)
      
      // 条件查询
      var users []User
      db.Where("name LIKE ?", "%张%").Find(&users)
      fmt.Printf("条件查询结果: %+v\n", users)
      
      // 更新
      db.Model(&foundUser).Update("name", "张三三")
      
      // 批量更新
      db.Model(&User{}).Where("created_at < ?", time.Now().AddDate(0, -1)).Update("name", "Old User")
      
      // 删除
      db.Delete(&foundUser)
      
      // 软删除（需要模型包含DeletedAt字段）
      // db.Delete(&User{}, 1) // 软删除ID为1的记录
      // db.Unscoped().Delete(&User{}, 1) // 硬删除
      
      // 关联查询（假设有Article模型与User关联）
      // db.Preload("Articles").Find(&users)
  }
  ```

### 5. 常见数据库驱动

#### MySQL
- **驱动**：`github.com/go-sql-driver/mysql`
- **连接字符串**：`user:password@tcp(host:port)/dbname?charset=utf8mb4&parseTime=True&loc=Local`

#### PostgreSQL
- **驱动**：`github.com/lib/pq` 或 `github.com/jackc/pgx`
- **连接字符串**：`host=localhost port=5432 user=postgres password=password dbname=dbname sslmode=disable`

#### SQLite
- **驱动**：`github.com/mattn/go-sqlite3`
- **连接字符串**：`file:./dbname.db?cache=shared&mode=rwc`

#### MongoDB
- **驱动**：`go.mongodb.org/mongo-driver/mongo`
- **使用示例**：
  ```go
  package main

  import (
      "context"
      "fmt"
      "time"
      
      "go.mongodb.org/mongo-driver/mongo"
      "go.mongodb.org/mongo-driver/mongo/options"
      "go.mongodb.org/mongo-driver/bson"
  )

  type User struct {
      ID        string    `bson:"_id,omitempty"`
      Name      string    `bson:"name"`
      Email     string    `bson:"email"`
      CreatedAt time.Time `bson:"created_at"`
  }

  func main() {
      // 设置客户端选项
      clientOptions := options.Client().ApplyURI("mongodb://localhost:27017")
      
      // 连接MongoDB
      ctx, cancel := context.WithTimeout(context.Background(), 10*time.Second)
      defer cancel()
      
      client, err := mongo.Connect(ctx, clientOptions)
      if err != nil {
          fmt.Println(err)
          return
      }
      
      // 验证连接
      err = client.Ping(ctx, nil)
      if err != nil {
          fmt.Println(err)
          return
      }
      fmt.Println("成功连接到MongoDB")
      
      // 访问集合
      collection := client.Database("testdb").Collection("users")
      
      // 插入文档
      user := User{
          Name:      "张三",
          Email:     "zhangsan@example.com",
          CreatedAt: time.Now(),
      }
      
      result, err := collection.InsertOne(ctx, user)
      if err != nil {
          fmt.Println(err)
          return
      }
      fmt.Printf("插入成功，ID: %v\n", result.InsertedID)
      
      // 查询文档
      filter := bson.D{{"name", "张三"}}
      var resultUser User
      err = collection.FindOne(ctx, filter).Decode(&resultUser)
      if err != nil {
          fmt.Println(err)
          return
      }
      fmt.Printf("查询结果: %+v\n", resultUser)
      
      // 更新文档
      update := bson.D{
          {"$set", bson.D{{"name", "张三三"}}},
      }
      _, err = collection.UpdateOne(ctx, filter, update)
      if err != nil {
          fmt.Println(err)
          return
      }
      
      // 删除文档
      _, err = collection.DeleteOne(ctx, filter)
      if err != nil {
          fmt.Println(err)
          return
      }
      
      // 关闭连接
      err = client.Disconnect(ctx)
      if err != nil {
          fmt.Println(err)
          return
      }
      fmt.Println("成功断开MongoDB连接")
  }
  ```

## 常见面试问题

1. **Go的database/sql包与ORM的区别？**
   - database/sql：标准库提供的底层接口，更灵活但需要手动处理SQL
   - ORM：对象关系映射库（如GORM），更高级的抽象，简化数据库操作
   - 选择依据：简单项目可用ORM提高开发效率，复杂查询可能需要直接使用database/sql

2. **database/sql中的连接池是如何工作的？**
   - sql.DB对象维护一个连接池
   - 连接池自动管理空闲连接和活跃连接
   - 可以通过SetMaxOpenConns、SetMaxIdleConns、SetConnMaxLifetime等方法配置
   - 连接在查询完成后返回池中，而不是关闭

3. **预编译语句的作用是什么？**
   - 提高性能：数据库可以缓存预编译语句的执行计划
   - 防止SQL注入：参数化查询避免直接拼接SQL
   - 适合重复执行的SQL语句

4. **GORM的优势是什么？**
   - 提供丰富的CRUD操作API
   - 自动迁移功能
   - 支持关联查询
   - 钩子函数（BeforeSave、AfterSave等）
   - 事务支持
   - 支持多种数据库

5. **如何处理数据库连接错误？**
   - 使用Ping()方法验证连接
   - 实现重试机制
   - 使用连接池配置适当的超时时间
   - 记录详细的错误日志
   - 实现健康检查端点

## 最佳实践

1. **连接池管理**：
   ```go
   // 设置连接池参数
   db.SetMaxOpenConns(25)         // 最大打开连接数
   db.SetMaxIdleConns(5)          // 最大空闲连接数
   db.SetConnMaxLifetime(5 * time.Minute) // 连接最大生存时间
   ```

2. **错误处理**：
   - 检查所有数据库操作返回的错误
   - 区分不同类型的错误（如连接错误、查询错误、约束冲突等）
   - 提供友好的错误消息

3. **防止SQL注入**：
   - 始终使用参数化查询
   - 避免字符串拼接SQL
   - 对用户输入进行验证和转义

4. **事务管理**：
   - 对需要原子性的操作使用事务
   - 确保在defer函数中正确处理事务回滚
   - 避免在事务中执行长时间操作

5. **性能优化**：
   - 使用索引优化查询
   - 只查询需要的字段
   - 批量操作代替单次操作
   - 使用连接池减少连接开销

6. **数据迁移**：
   - 使用数据库迁移工具（如golang-migrate）
   - 版本化管理数据库结构变更
   - 记录迁移历史

## 快速入门提示

- 首先学习标准库database/sql的基本使用
- 然后学习预编译语句和事务的使用
- 尝试使用GORM等ORM库简化开发
- 学习如何配置和优化连接池
- 了解常见数据库（MySQL、PostgreSQL、MongoDB）的特性和使用方法
- 练习编写完整的CRUD操作
- 学习数据库索引和查询优化
- 尝试实现数据库迁移和版本管理
- 学习如何监控和排查数据库问题