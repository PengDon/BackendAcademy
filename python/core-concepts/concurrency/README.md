# Python并发编程知识点

## 核心概念速查

### 1. 线程 (Threading)
- **概念**：同一进程内的轻量级执行单元，共享内存空间
- **优势**：线程间通信简单，创建开销小
- **局限**：受GIL(全局解释器锁)限制，多线程在CPU密集型任务上性能提升有限
- **模块**：`threading`
- **快速示例**：
  ```python
  import threading
  import time
  
  def worker(num):
      """线程工作函数"""
      print(f"线程 {num} 开始工作")
      time.sleep(2)  # 模拟工作
      print(f"线程 {num} 完成工作")
      return
  
  # 创建并启动线程
  threads = []
  for i in range(5):
      t = threading.Thread(target=worker, args=(i,))
      threads.append(t)
      t.start()
  
  # 等待所有线程完成
  for t in threads:
      t.join()
  
  print("所有线程已完成")
  ```

### 2. 进程 (Multiprocessing)
- **概念**：独立的执行单元，拥有自己的内存空间
- **优势**：不受GIL限制，适合CPU密集型任务，真正的并行执行
- **局限**：进程间通信较复杂，创建开销大
- **模块**：`multiprocessing`
- **快速示例**：
  ```python
  import multiprocessing
  import time
  
  def worker(num):
      """进程工作函数"""
      print(f"进程 {num} 开始工作")
      time.sleep(2)  # 模拟工作
      print(f"进程 {num} 完成工作")
      return
  
  if __name__ == '__main__':  # 必要的保护
      # 创建进程池
      with multiprocessing.Pool(processes=3) as pool:
          # 异步执行任务
          results = pool.map(worker, range(5))
      
      print("所有进程已完成")
  ```

### 3. 协程 (Coroutines)
- **概念**：单线程内的协作式并发，通过显式切换实现多任务
- **优势**：低开销，适合I/O密集型任务
- **语法**：使用`async/await`关键字
- **模块**：`asyncio`
- **快速示例**：
  ```python
  import asyncio
  import time
  
  async def worker(num):
      """协程工作函数"""
      print(f"协程 {num} 开始工作")
      await asyncio.sleep(2)  # 模拟异步等待
      print(f"协程 {num} 完成工作")
      return num * num
  
  async def main():
      # 创建协程任务列表
      tasks = [worker(i) for i in range(5)]
      
      # 并发执行所有任务
      results = await asyncio.gather(*tasks)
      print(f"所有协程结果: {results}")
  
  # 运行主协程
  if __name__ == "__main__":
      asyncio.run(main())
      print("所有协程已完成")
  ```

### 4. 异步I/O (Asynchronous I/O)
- **概念**：非阻塞式I/O操作，避免线程阻塞
- **优势**：高并发处理I/O密集型任务，低内存占用
- **核心概念**：事件循环(Event Loop)、Future、Task
- **快速示例**：
  ```python
  import asyncio
  
  async def fetch_data(delay, value):
      """模拟异步获取数据"""
      print(f"开始获取数据: {value}")
      await asyncio.sleep(delay)
      print(f"数据 {value} 获取完成")
      return f"数据 {value}"
  
  async def main():
      # 创建事件循环任务
      task1 = asyncio.create_task(fetch_data(2, 1))
      task2 = asyncio.create_task(fetch_data(1, 2))
      
      # 等待任务完成
      result1 = await task1
      result2 = await task2
      
      print(f"结果: {result1}, {result2}")
  
  # 运行异步程序
  if __name__ == "__main__":
      asyncio.run(main())
  ```

### 5. 同步原语

#### 线程同步
- **锁 (Lock)**：确保同一时间只有一个线程可以访问共享资源
- **递归锁 (RLock)**：允许同一线程多次获取锁
- **条件变量 (Condition)**：用于线程间通信
- **事件 (Event)**：用于线程间信号通知
- **快速示例**：
  ```python
  import threading
  import time
  
  # 共享资源
  counter = 0
  lock = threading.Lock()
  
  def increment():
      global counter
      for _ in range(100000):
          with lock:  # 自动获取和释放锁
              counter += 1
  
  # 创建线程
  threads = [threading.Thread(target=increment) for _ in range(5)]
  
  # 启动线程
  for t in threads:
      t.start()
  
  # 等待线程完成
  for t in threads:
      t.join()
  
  print(f"最终计数器值: {counter}")  # 应该是500000
  ```

#### 进程同步
- **进程锁 (Lock)**：类似于线程锁
- **共享内存**：使用`Value`和`Array`在进程间共享数据
- **队列 (Queue)**：用于进程间安全通信
- **快速示例**：
  ```python
  from multiprocessing import Process, Lock, Value
  import time
  
  def increment(counter, lock):
      for _ in range(10000):
          with lock:
              counter.value += 1
  
  if __name__ == '__main__':
      # 共享计数器和锁
      counter = Value('i', 0)  # 'i'表示整数类型
      lock = Lock()
      
      # 创建进程
      processes = [Process(target=increment, args=(counter, lock)) for _ in range(5)]
      
      # 启动进程
      for p in processes:
          p.start()
      
      # 等待进程完成
      for p in processes:
          p.join()
      
      print(f"最终计数器值: {counter.value}")  # 应该是50000
  ```

### 6. 进程池和线程池
- **概念**：预创建的进程或线程集合，用于执行多个任务
- **优势**：减少创建和销毁的开销，控制并发数量
- **模块**：`concurrent.futures`
- **快速示例**：
  ```python
  from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
  import time
  
  def task(num):
      print(f"执行任务 {num}")
      time.sleep(1)  # 模拟工作
      return num * num
  
  def main():
      # 使用线程池
      print("使用线程池:")
      with ThreadPoolExecutor(max_workers=3) as executor:
          # 提交任务
          futures = [executor.submit(task, i) for i in range(5)]
          
          # 获取结果
          for future in futures:
              print(f"结果: {future.result()}")
      
      # 使用进程池
      print("\n使用进程池:")
      with ProcessPoolExecutor(max_workers=3) as executor:
          # map方法更简洁
          results = executor.map(task, range(5))
          
          # 获取结果
          for result in results:
              print(f"结果: {result}")
  
  if __name__ == '__main__':
      main()
  ```

## 常见面试问题

1. **GIL (全局解释器锁)是什么？它如何影响Python多线程？**
   - GIL是Python解释器的一个特性，确保同一时间只有一个线程执行Python字节码
   - 它使得Python多线程在CPU密集型任务上不能利用多核优势
   - 对于I/O密集型任务，线程切换发生在I/O等待期间，所以影响较小

2. **线程和进程的区别？**
   - 线程共享进程的内存空间，进程有独立的内存空间
   - 线程间通信简单，进程间通信复杂（需要IPC机制）
   - 线程创建开销小，进程创建开销大
   - 多进程可以利用多核，多线程受GIL限制

3. **协程与线程的区别？**
   - 协程是单线程的，线程是多线程的
   - 协程由程序员控制切换，线程由操作系统调度
   - 协程切换开销小，线程切换开销大
   - 协程适合I/O密集型任务，线程在多核CPU上可用于计算密集型任务

4. **如何选择合适的并发方式？**
   - I/O密集型任务：协程(`asyncio`) > 线程池(`ThreadPoolExecutor`) > 多线程
   - CPU密集型任务：进程池(`ProcessPoolExecutor`) > 多进程
   - 混合任务：考虑结合使用不同的并发方式

5. **什么是死锁？如何避免？**
   - 死锁：两个或多个线程/进程互相等待对方释放资源，导致永远阻塞
   - 避免方法：
     - 按固定顺序获取锁
     - 使用超时机制
     - 使用上下文管理器自动释放锁
     - 最小化锁的持有时间

## 最佳实践

1. **根据任务类型选择合适的并发模型**：
   - I/O密集型：优先使用`asyncio`或线程池
   - CPU密集型：优先使用进程池

2. **避免共享状态**：
   - 尽量使用不可变数据
   - 当必须共享状态时，使用同步原语保护

3. **使用上下文管理器**：
   - 使用`with`语句自动管理锁的获取和释放
   - 避免忘记释放锁导致的死锁

4. **合理设置并发数量**：
   - 线程池：通常设置为CPU核心数的2-4倍
   - 进程池：通常设置为CPU核心数或CPU核心数+1

5. **避免阻塞操作**：
   - 在异步代码中避免使用阻塞函数
   - 使用异步版本的库函数（如`asyncio.sleep()`代替`time.sleep()`）

6. **使用高级API**：
   - 优先使用`concurrent.futures`的高级接口
   - 使用`asyncio`的高级API如`gather()`和`wait()`

7. **处理异常**：
   - 确保在线程、进程和协程中正确捕获和处理异常
   - 使用try-except-finally确保资源正确释放

## 快速入门提示

- 理解不同并发模型的基本概念和适用场景
- 学习使用`threading`和`multiprocessing`模块
- 掌握`asyncio`库的基本使用，理解`async/await`语法
- 练习使用进程池和线程池
- 学习如何处理并发中的同步和通信问题
- 理解GIL的影响和限制
- 尝试解决实际问题，如Web服务器、数据处理等