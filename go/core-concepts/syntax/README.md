# Go语言语法知识点

## 核心概念速查

### 1. 基础语法
- **包声明**：每个Go文件都属于一个包
- **导入包**：使用`import`关键字
- **函数声明**：使用`func`关键字
- **变量声明**：多种方式（var, :=）
- **入口函数**：main包中的main函数
- **快速示例**：
  ```go
  // 包声明
  package main
  
  // 导入包
  import (
      "fmt"
  )
  
  // 主函数
  func main() {
      fmt.Println("Hello, Go!")
  }
  ```

### 2. 数据类型
- **基本类型**：
  - 整数类型：int, int8, int16, int32, int64, uint等
  - 浮点类型：float32, float64
  - 复数类型：complex64, complex128
  - 布尔类型：bool
  - 字符串：string
- **复合类型**：
  - 数组：`[n]T`
  - 切片：`[]T`
  - 映射：`map[K]V`
  - 结构体：`struct{...}`
  - 通道：`chan T`
- **快速示例**：
  ```go
  // 变量声明
  var a int = 10
  var b = "Go"
  c := 3.14 // 短变量声明
  
  // 数组
  var arr [5]int
  arr[0] = 1
  arr2 := [3]int{1, 2, 3}
  
  // 切片
  slice := []int{1, 2, 3, 4, 5}
  slice2 := make([]int, 5, 10) // 长度5，容量10
  
  // 映射
  m := make(map[string]int)
  m["one"] = 1
  m2 := map[string]int{"one": 1, "two": 2}
  
  // 结构体
  type Person struct {
      Name string
      Age  int
  }
  p := Person{Name: "Alice", Age: 30}
  ```

### 3. 控制结构
- **if-else**：条件语句
- **switch-case**：多分支语句
- **for**：循环语句（Go只有for循环，没有while和do-while）
- **range**：用于遍历数组、切片、映射等
- **快速示例**：
  ```go
  // if-else
  if x > 10 {
      fmt.Println("x > 10")
  } else if x < 0 {
      fmt.Println("x < 0")
  } else {
      fmt.Println("0 <= x <= 10")
  }
  
  // switch-case
  switch day {
  case "Monday":
      fmt.Println("周一")
  case "Tuesday":
      fmt.Println("周二")
  default:
      fmt.Println("其他")
  }
  
  // for循环
  for i := 0; i < 10; i++ {
      fmt.Println(i)
  }
  
  // 相当于while循环
  for x < 100 {
      x *= 2
  }
  
  // 无限循环
  for {
      // 代码
  }
  
  // range遍历
  for index, value := range slice {
      fmt.Printf("索引: %d, 值: %v\n", index, value)
  }
  ```

### 4. 函数
- **基本函数**：带参数和返回值的函数
- **多返回值**：Go函数可以返回多个值
- **命名返回值**：可以为返回值命名
- **可变参数**：`...T`表示可变数量的参数
- **匿名函数**：没有名字的函数
- **快速示例**：
  ```go
  // 基本函数
  func add(a, b int) int {
      return a + b
  }
  
  // 多返回值
  func swap(a, b string) (string, string) {
      return b, a
  }
  
  // 命名返回值
  func split(sum int) (x, y int) {
      x = sum * 4 / 9
      y = sum - x
      return // 裸返回
  }
  
  // 可变参数
  func sum(numbers ...int) int {
      total := 0
      for _, num := range numbers {
          total += num
      }
      return total
  }
  
  // 匿名函数
  f := func(x int) int {
      return x * x
  }
  result := f(5) // 25
  ```

### 5. 指针
- **指针类型**：`*T`表示T类型的指针
- **取地址运算符**：`&`获取变量地址
- **解引用运算符**：`*`访问指针指向的值
- **快速示例**：
  ```go
  var p *int
  i := 42
  p = &i // p指向i
  fmt.Println(*p) // 输出42
  *p = 21 // 修改i的值
  fmt.Println(i) // 输出21
  ```

### 6. 接口与接口实现
- **接口声明**：只包含方法签名，没有实现
- **隐式实现**：类型实现了接口的所有方法即实现了该接口
- **空接口**：`interface{}`可以容纳任何类型
- **类型断言**：`value, ok := x.(T)`判断接口类型
- **快速示例**：
  ```go
  // 接口声明
  type Reader interface {
      Read(p []byte) (n int, err error)
  }
  
  // 隐式实现接口
  type File struct {
      // 字段
  }
  
  func (f *File) Read(p []byte) (n int, err error) {
      // 实现Read方法
      return 0, nil
  }
  
  // 接口作为参数
  func process(r Reader) {
      // 使用Reader接口
  }
  
  // 类型断言
  var i interface{} = "hello"
  s, ok := i.(string)
  if ok {
      fmt.Println(s)
  }
  ```

## 常见面试问题

1. **Go语言的主要特点？**
   - 简单性：语法简洁，易于学习
   - 并发支持：goroutine和channel
   - 内存安全：垃圾回收
   - 静态类型：编译时类型检查
   - 快速编译：编译速度快

2. **Go中值类型和引用类型的区别？**
   - 值类型：int, float, bool, string, array, struct
   - 引用类型：slice, map, channel, pointer
   - 值类型赋值是复制，引用类型赋值是共享底层数据

3. **Go语言的defer关键字作用？**
   - 延迟执行函数，在函数返回前执行
   - 多个defer按LIFO（后进先出）顺序执行
   - 常用于资源清理（文件关闭、锁释放等）

4. **Go语言中的nil和null的区别？**
   - nil是Go中的零值，用于指针、切片、映射、通道、接口和函数类型
   - null是其他语言中的空指针表示
   - Go中nil不是一个关键字，而是一个预定义标识符

5. **Go语言的包管理机制？**
   - Go Modules：go.mod和go.sum文件
   - GOPATH模式（较旧的方式）
   - 可以指定版本依赖

## 最佳实践

1. **使用短变量声明**：在函数内部使用`:=`
2. **使用defer释放资源**：确保资源被正确清理
3. **避免使用init函数**：可能导致依赖关系复杂
4. **接口小而专注**：遵循接口隔离原则
5. **错误处理**：显式检查错误，不要忽略
6. **使用const声明常量**：对于不会改变的值
7. **使用go vet和golint**：检查代码质量

## 快速入门提示

- 理解Go的类型系统：值类型vs引用类型
- 掌握基本的控制结构和函数定义
- 学习使用defer进行资源管理
- 熟悉Go的错误处理方式
- 理解接口的隐式实现机制
- 练习使用go mod进行包管理