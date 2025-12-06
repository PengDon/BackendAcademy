# Go并发编程(goroutines)知识点

## 核心概念速查

### 1. Goroutine基础
- **概念**：Go语言的轻量级线程，由Go运行时管理
- **创建方式**：使用`go`关键字
- **特点**：
  - 占用内存小（约2KB堆栈）
  - 由Go运行时调度，不是直接映射到系统线程
  - 多个goroutine可能运行在同一个系统线程上
- **快速示例**：
  ```go
  func sayHello() {
      fmt.Println("Hello from goroutine!")
  }
  
  func main() {
      go sayHello() // 启动一个goroutine
      fmt.Println("Hello from main!")
      time.Sleep(100 * time.Millisecond) // 等待goroutine执行完成
  }
  ```

### 2. Channel（通道）
- **概念**：goroutine之间的通信机制，用于传递数据
- **类型**：
  - **无缓冲通道**：`make(chan T)`，发送和接收操作都会阻塞
  - **带缓冲通道**：`make(chan T, capacity)`，缓冲区满时发送阻塞，空时接收阻塞
- **操作**：
  - 发送：`ch <- value`
  - 接收：`value <- ch` 或 `value, ok := <-ch`
  - 关闭：`close(ch)`
- **快速示例**：
  ```go
  // 无缓冲通道
  unbuffered := make(chan int)
  
  go func() {
      unbuffered <- 42 // 发送操作会阻塞，直到有接收者准备好
  }()
  
  value := <-unbuffered // 接收操作会阻塞，直到有发送者发送数据
  fmt.Println(value) // 输出42
  
  // 带缓冲通道
  buffered := make(chan string, 2)
  buffered <- "hello" // 不会阻塞，因为缓冲区未满
  buffered <- "world" // 不会阻塞，因为缓冲区未满
  // buffered <- "extra" // 会阻塞，因为缓冲区已满
  
  fmt.Println(<-buffered) // 输出hello
  fmt.Println(<-buffered) // 输出world
  ```

### 3. Select语句
- **概念**：用于等待多个通道操作
- **特点**：
  - 类似于switch语句，但每个case都是一个通道操作
  - 随机选择一个就绪的case执行
  - 如果没有就绪的case，且有default则执行default，否则阻塞
- **快速示例**：
  ```go
  ch1 := make(chan int)
  ch2 := make(chan string)
  
  go func() {
      time.Sleep(100 * time.Millisecond)
      ch1 <- 42
  }()
  
  go func() {
      time.Sleep(50 * time.Millisecond)
      ch2 <- "hello"
  }()
  
  // 等待任意一个通道就绪
  select {
  case num := <-ch1:
      fmt.Println("从ch1接收到:", num)
  case str := <-ch2:
      fmt.Println("从ch2接收到:", str)
  case <-time.After(200 * time.Millisecond):
      fmt.Println("超时")
  }
  ```

### 4. 同步原语（sync包）
- **互斥锁（Mutex）**：保护共享资源
- **读写锁（RWMutex）**：允许多个读操作同时进行，但写操作需要独占
- **等待组（WaitGroup）**：等待一组goroutine完成
- **条件变量（Cond）**：协调goroutine的执行
- **一次性初始化（Once）**：确保某个函数只执行一次
- **快速示例**：
  ```go
  // Mutex示例
  var mu sync.Mutex
  var counter int
  
  func increment() {
      mu.Lock()
      defer mu.Unlock()
      counter++
  }
  
  // WaitGroup示例
  var wg sync.WaitGroup
  
  for i := 0; i < 5; i++ {
      wg.Add(1) // 增加等待计数
      go func(id int) {
          defer wg.Done() // 完成时减少计数
          fmt.Println("Goroutine", id)
      }(i)
  }
  
  wg.Wait() // 等待所有goroutine完成
  fmt.Println("所有goroutine已完成")
  ```

### 5. 常见并发模式
- **工作池模式**：固定数量的goroutine处理任务队列
- **生产者-消费者模式**：一个或多个生产者生成数据，一个或多个消费者处理数据
- **Fan-out/Fan-in模式**：多个goroutine并行处理，然后合并结果
- **快速示例**：
  ```go
  // 工作池模式
  func worker(id int, jobs <-chan int, results chan<- int) {
      for j := range jobs {
          fmt.Println("worker", id, "processing job", j)
          results <- j * 2
      }
  }
  
  func main() {
      jobs := make(chan int, 100)
      results := make(chan int, 100)
      
      // 启动3个worker
      for w := 1; w <= 3; w++ {
          go worker(w, jobs, results)
      }
      
      // 发送5个任务
      for j := 1; j <= 5; j++ {
          jobs <- j
      }
      close(jobs)
      
      // 收集结果
      for a := 1; a <= 5; a++ {
          <-results
      }
  }
  ```

## 常见面试问题

1. **Goroutine和线程的区别？**
   - 内存占用：Goroutine初始堆栈约2KB，线程约1MB
   - 调度：Goroutine由Go运行时调度，线程由操作系统调度
   - 上下文切换：Goroutine切换成本低，线程切换成本高
   - 数量：一台机器可以支持数百万Goroutine，但只能支持数千线程

2. **无缓冲通道和带缓冲通道的区别？**
   - 无缓冲通道：发送和接收操作必须同时准备好
   - 带缓冲通道：发送操作在缓冲区未满时不阻塞，接收操作在缓冲区非空时不阻塞
   - 同步性：无缓冲通道是同步的，带缓冲通道可以是异步的

3. **如何优雅地关闭通道？**
   - 由发送方关闭通道
   - 接收方使用`for range`或`value, ok := <-ch`检测通道是否关闭
   - 避免重复关闭或向已关闭通道发送数据

4. **Go中的竞态条件如何避免？**
   - 使用互斥锁（sync.Mutex）保护共享资源
   - 使用通道进行goroutine间通信
   - 避免共享可变状态
   - 使用`go run -race`命令检测竞态条件

5. **context包的作用？**
   - 用于跨API边界和goroutine传递截止时间、取消信号和请求相关值
   - 主要用于控制goroutine的生命周期
   - 常见方法：WithCancel, WithTimeout, WithDeadline, WithValue

## 最佳实践

1. **使用WaitGroup等待goroutine完成**：避免主函数过早退出
2. **使用defer清理资源**：确保锁被释放，通道被关闭
3. **避免goroutine泄漏**：确保所有启动的goroutine都能正常退出
4. **使用context进行取消控制**：在需要取消长时间运行的操作时
5. **优先使用通道进行通信**：遵循"不要通过共享内存来通信，而应该通过通信来共享内存"
6. **限制goroutine数量**：使用工作池模式控制并发度
7. **避免向已关闭通道发送数据**：会导致panic
8. **避免在一个goroutine中多次使用select阻塞**：可能导致饥饿

## 快速入门提示

- 理解goroutine的轻量级特性和创建方式
- 掌握channel的基本操作和阻塞特性
- 学习使用select语句处理多个通道操作
- 熟悉sync包中的同步原语
- 练习实现常见的并发模式
- 了解如何避免常见的并发问题（竞态条件、死锁、泄漏）