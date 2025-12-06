# Java并发编程知识点

## 核心概念速查

### 1. 线程基础
- **创建线程的方式**：
  - 继承Thread类
  - 实现Runnable接口
  - 实现Callable接口（结合Future）
- **线程状态**：NEW、RUNNABLE、BLOCKED、WAITING、TIMED_WAITING、TERMINATED
- **快速示例**：
  ```java
  // 方式1：继承Thread
  class MyThread extends Thread {
      @Override
      public void run() {
          System.out.println("Thread running");
      }
  }
  
  // 方式2：实现Runnable
  Runnable task = () -> System.out.println("Task running");
  Thread thread = new Thread(task);
  
  // 启动线程
  thread.start();
  ```

### 2. 线程同步机制
- **synchronized关键字**：
  - 同步方法
  - 同步代码块
  - 类锁
- **ReentrantLock**：显式锁，提供比synchronized更灵活的锁定机制
- **volatile关键字**：保证可见性，防止指令重排序
- **快速示例**：
  ```java
  // synchronized方法
  public synchronized void synchronizedMethod() {
      // 同步代码
  }
  
  // synchronized代码块
  public void method() {
      synchronized (this) {
          // 同步代码
      }
  }
  
  // ReentrantLock使用
  Lock lock = new ReentrantLock();
  try {
      lock.lock();
      // 临界区
  } finally {
      lock.unlock();
  }
  ```

### 3. 线程通信
- **wait()/notify()/notifyAll()**：基于对象监视器的线程通信
- **Condition接口**：与Lock配合使用的线程通信机制
- **BlockingQueue**：阻塞队列实现线程间通信
- **快速示例**：
  ```java
  // wait()/notify()
  synchronized (sharedObject) {
      while (conditionNotMet) {
          sharedObject.wait(); // 等待通知
      }
      // 处理任务
      sharedObject.notify(); // 通知其他线程
  }
  
  // BlockingQueue示例
  BlockingQueue<String> queue = new LinkedBlockingQueue<>();
  // 生产者
  queue.put("Task"); // 满时阻塞
  // 消费者
  String task = queue.take(); // 空时阻塞
  ```

### 4. 并发工具类
- **Executor框架**：线程池管理
  - ExecutorService
  - ThreadPoolExecutor
  - ForkJoinPool
- **线程安全集合**：
  - ConcurrentHashMap
  - CopyOnWriteArrayList
  - BlockingQueue系列
- **并发工具**：
  - CountDownLatch
  - CyclicBarrier
  - Semaphore
  - Exchanger
  - Phaser
- **快速示例**：
  ```java
  // 线程池使用
  ExecutorService executor = Executors.newFixedThreadPool(5);
  for (int i = 0; i < 10; i++) {
      executor.submit(() -> {
          // 执行任务
      });
  }
  executor.shutdown();
  
  // CountDownLatch示例
  CountDownLatch latch = new CountDownLatch(3);
  for (int i = 0; i < 3; i++) {
      new Thread(() -> {
          // 执行任务
          latch.countDown();
      }).start();
  }
  latch.await(); // 等待所有线程完成
  ```

### 5. Java 8+ 并发特性
- **CompletableFuture**：异步编程工具
- **并行Stream**：并行数据处理
- **快速示例**：
  ```java
  // CompletableFuture示例
  CompletableFuture<String> future = CompletableFuture.supplyAsync(() -> {
      // 异步执行任务
      return "Result"; 
  }).thenApply(result -> {
      // 处理结果
      return result.toUpperCase();
  }).exceptionally(ex -> {
      // 异常处理
      return "Error"; 
  });
  
  // 并行Stream
  List<Integer> list = Arrays.asList(1, 2, 3, 4, 5);
  int sum = list.parallelStream()
               .mapToInt(i -> i * 2)
               .sum();
  ```

## 常见面试问题

1. **sleep()和wait()的区别？**
   - sleep()是Thread类方法，wait()是Object类方法
   - sleep()不释放锁，wait()释放锁
   - sleep()不需要在同步代码块中调用，wait()需要

2. **synchronized和ReentrantLock的区别？**
   - synchronized是关键字，ReentrantLock是类
   - ReentrantLock提供更灵活的API：可中断、公平锁、条件变量
   - ReentrantLock需要手动释放锁（finally块中）

3. **volatile关键字的作用？**
   - 保证可见性：一个线程修改后，其他线程立即可见
   - 防止指令重排序：如双重检查锁定的单例模式
   - 不保证原子性

4. **线程池的工作原理？**
   - 核心线程数、最大线程数、工作队列、拒绝策略
   - 当提交任务时，优先创建核心线程，核心线程满则放入队列，队列满则创建非核心线程，达到最大线程数则执行拒绝策略

5. **ConcurrentHashMap的实现原理？**
   - JDK 7：分段锁（Segment + HashEntry）
   - JDK 8+：CAS + synchronized + 红黑树，粒度更细

## 最佳实践

1. **优先使用线程池**：避免频繁创建销毁线程
2. **使用Lock代替synchronized**：在需要高级功能时
3. **使用并发集合**：ConcurrentHashMap等，避免手动同步
4. **避免死锁**：
   - 按固定顺序获取锁
   - 设置超时时间
   - 使用Lock的tryLock()方法
5. **减少锁的持有时间**：提高并发性能
6. **使用CountDownLatch/CyclicBarrier**：简化多线程协作
7. **Java 8+推荐使用CompletableFuture**：异步编程更便捷

## 快速入门提示

- 理解线程的生命周期和状态转换
- 掌握基本的同步机制（synchronized、Lock）
- 学习使用线程池和并发工具类
- 了解线程安全的集合类
- 练习编写生产者-消费者模式
- 学习使用Java 8+的CompletableFuture进行异步编程