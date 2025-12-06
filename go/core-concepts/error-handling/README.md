# Go错误处理知识点

## 核心概念速查

### 1. 错误接口
- **error接口定义**：
  ```go
  type error interface {
      Error() string
  }
  ```
- **特点**：Go使用显式的错误返回，而不是异常
- **快速示例**：
  ```go
  func divide(a, b int) (int, error) {
      if b == 0 {
          return 0, errors.New("除数不能为零")
      }
      return a / b, nil
  }
  ```

### 2. 创建错误的方式
- **errors.New()**：创建简单错误
- **fmt.Errorf()**：格式化错误信息
- **自定义错误类型**：实现error接口
- **快速示例**：
  ```go
  import (
      "errors"
      "fmt"
  )
  
  // 使用errors.New
  err1 := errors.New("发生错误")
  
  // 使用fmt.Errorf
  name := "user"
  err2 := fmt.Errorf("用户 %s 不存在", name)
  
  // 自定义错误类型
  type ValidationError struct {
      Field   string
      Message string
  }
  
  func (e ValidationError) Error() string {
      return fmt.Sprintf("字段 %s 验证失败: %s", e.Field, e.Message)
  }
  
  // 使用自定义错误
  err3 := ValidationError{Field: "email", Message: "无效的邮箱格式"}
  ```

### 3. 错误处理模式
- **显式检查**：立即检查并处理错误
- **错误传递**：将错误包装后向上传递
- **忽略错误**：使用下划线`_`忽略
- **快速示例**：
  ```go
  // 显式检查
  result, err := divide(10, 0)
  if err != nil {
      fmt.Println("错误:", err)
      return
  }
  fmt.Println("结果:", result)
  
  // 错误传递
  func processFile(filename string) error {
      data, err := readFile(filename)
      if err != nil {
          return fmt.Errorf("处理文件失败: %w", err) // 使用%w包装错误
      }
      // 处理数据...
      return nil
  }
  
  // 忽略错误
  data, _ := readFile("config.txt") // 忽略可能的错误
  ```

### 4. 错误包装和解包装（Go 1.13+）
- **包装错误**：使用`%w`动词在`fmt.Errorf`中包装错误
- **解包装错误**：使用`errors.Unwrap()`、`errors.Is()`、`errors.As()`
- **快速示例**：
  ```go
  import "errors"
  
  // 定义基础错误
  var ErrNotFound = errors.New("资源未找到")
  
  // 包装错误
  err := fmt.Errorf("查询失败: %w", ErrNotFound)
  
  // 检查错误是否包含特定错误
  if errors.Is(err, ErrNotFound) {
      fmt.Println("资源确实未找到")
  }
  
  // 类型断言
  var validationErr ValidationError
  if errors.As(err, &validationErr) {
      fmt.Printf("验证错误在字段 %s: %s\n", validationErr.Field, validationErr.Message)
  }
  ```

### 5. panic和recover
- **panic**：运行时错误，会导致程序崩溃（除非被recover）
- **recover**：用于捕获panic，通常在defer函数中使用
- **defer**：延迟执行函数，即使发生panic也会执行
- **快速示例**：
  ```go
  func safeDivide(a, b int) (result int, err error) {
      defer func() {
          if r := recover(); r != nil {
              err = fmt.Errorf("发生panic: %v", r)
              result = 0
          }
      }()
      
      if b == 0 {
          panic("除数不能为零")
      }
      
      return a / b, nil
  }
  
  func main() {
      result, err := safeDivide(10, 0)
      if err != nil {
          fmt.Println("捕获到错误:", err) // 输出错误信息，程序不会崩溃
      } else {
          fmt.Println("结果:", result)
      }
  }
  ```

## 常见面试问题

1. **Go为什么使用错误返回而不是异常？**
   - 显式性：错误处理变得明确可见
   - 可读性：代码流程更清晰
   - 性能：避免异常的栈展开开销
   - 迫使开发者思考错误处理

2. **error接口和nil的关系？**
   - error是一个接口类型
   - nil是接口的零值
   - 只有当接口的类型和值都为nil时，接口才为nil

3. **errors.New和fmt.Errorf的区别？**
   - errors.New：创建简单的错误字符串
   - fmt.Errorf：可以格式化错误信息，并支持使用%w包装错误

4. **什么是错误包装？它的作用是什么？**
   - 错误包装：在保留原始错误信息的同时，添加上下文信息
   - 作用：提供更详细的错误上下文，便于调试和错误处理
   - 可以使用errors.Is和errors.As检查和提取原始错误

5. **何时使用panic，何时使用error？**
   - panic：用于不可恢复的致命错误，如索引越界、nil指针引用
   - error：用于可预期、可恢复的错误条件，如文件不存在、网络超时
   - 最佳实践：对外API应返回error，而不是使用panic

## 最佳实践

1. **始终检查错误**：不要忽略函数返回的错误
2. **提供有意义的错误信息**：包含上下文信息，便于调试
3. **使用错误包装**：向上传递错误时添加上下文
4. **定义错误变量**：对于常见错误，定义包级错误变量
5. **优先使用errors.Is和errors.As**：Go 1.13+推荐的错误检查方式
6. **不要过度使用panic**：通常只用于真正的致命错误
7. **在defer中使用recover**：用于保护公共API不崩溃
8. **考虑错误的层次结构**：为不同类型的错误定义不同的错误类型

## 快速入门提示

- 理解Go的显式错误处理哲学
- 掌握创建和检查错误的基本方法
- 学习使用错误包装来提供上下文
- 熟悉panic和recover的使用场景
- 练习编写健壮的错误处理代码
- 了解标准库中的常见错误模式