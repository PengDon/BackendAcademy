#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python异步编程示例
演示：asyncio库使用、协程、任务创建、异步IO操作
"""

import asyncio
import time

# 定义协程函数
async def fetch_data(delay, data_id):
    """模拟从网络获取数据的异步操作"""
    print(f"开始获取数据 {data_id}，延迟 {delay} 秒")
    # 使用await挂起协程，等待延迟完成，但不阻塞事件循环
    await asyncio.sleep(delay)
    print(f"数据 {data_id} 获取完成")
    return f"数据内容_{data_id}"

# 定义另一个协程函数
async def process_data(data_id):
    """模拟处理数据的异步操作"""
    print(f"开始处理数据 {data_id}")
    await asyncio.sleep(0.5)
    print(f"数据 {data_id} 处理完成")
    return f"处理后数据_{data_id}"

# 使用asyncio.gather同时运行多个协程
async def gather_example():
    print("\n=== 使用asyncio.gather并行执行 ===")
    start_time = time.time()
    
    # 同时执行多个协程，等待所有完成
    results = await asyncio.gather(
        fetch_data(2, 1),
        fetch_data(1, 2),
        fetch_data(3, 3)
    )
    
    end_time = time.time()
    print(f"所有操作完成，总耗时: {end_time - start_time:.2f} 秒")
    print(f"结果: {results}")

# 使用Task对象管理协程
async def task_example():
    print("\n=== 使用Task对象管理协程 ===")
    
    # 创建任务
    task1 = asyncio.create_task(fetch_data(2, 'A'))
    task2 = asyncio.create_task(fetch_data(1, 'B'))
    
    # 可以在任务运行时做其他操作
    print("任务已创建，继续执行其他操作...")
    
    # 等待任务完成
    result1 = await task1
    result2 = await task2
    
    print(f"任务结果: {result1}, {result2}")

# 异步工作流示例
async def workflow_example():
    print("\n=== 异步工作流示例 ===")
    
    # 先获取数据
    data = await fetch_data(2, 'X')
    print(f"获取到数据: {data}")
    
    # 然后处理数据
    processed = await process_data('X')
    print(f"处理后的数据: {processed}")

# 异步迭代器示例
async def async_iterator_example():
    print("\n=== 异步迭代器示例 ===")
    
    # 定义异步迭代器
    class AsyncCounter:
        def __init__(self, limit):
            self.limit = limit
            self.count = 0
        
        def __aiter__(self):
            return self
        
        async def __anext__(self):
            if self.count >= self.limit:
                raise StopAsyncIteration
            self.count += 1
            # 模拟异步操作
            await asyncio.sleep(0.5)
            return self.count
    
    # 使用异步迭代器
    async for i in AsyncCounter(5):
        print(f"异步迭代得到: {i}")

# 主协程函数
async def main():
    # 运行各种示例
    await gather_example()
    await task_example()
    await workflow_example()
    await async_iterator_example()

# 运行主协程
if __name__ == "__main__":
    print("Python异步编程示例开始执行...")
    # Python 3.7+
    asyncio.run(main())
    # 在Python 3.6及以下版本，可以使用:
    # loop = asyncio.get_event_loop()
    # loop.run_until_complete(main())
    # loop.close()
    print("\n所有异步操作执行完毕")