# Python快速入门与API速查表

## 快速入门示例

### 基础语法示例

```python
# 变量声明与初始化
age = 30
name = "Python学习者"
salary = 5000.50
is_employed = True

# 输出到控制台
print(f"Hello, {name}!")
print(f"年龄: {age}, 薪资: {salary:.2f}, 就业状态: {is_employed}")

# 条件语句
if age >= 18:
    print("成年人")
else:
    print("未成年人")

# if-elif-else结构
if age < 18:
    print("未成年")
elif 18 <= age < 60:
    print("成年人")
else:
    print("老年人")

# 循环语句 - for循环
print("\n循环示例:")
for i in range(1, 6):
    print(f"第 {i} 次循环")

# while循环
print("\nWhile循环示例:")
j = 1
while j <= 3:
    print(f"j = {j}")
    j += 1

# 列表操作
languages = ["Python", "Java", "Go"]
print("\n列表内容:")
for i, lang in enumerate(languages):
    print(f"索引 {i}: {lang}")

# 添加元素到列表
languages.append("JavaScript")
print(f"\n添加元素后的列表: {languages}")

# 元组操作
person = ("张三", 28, "工程师")
print(f"\n元组内容: {person}")
print(f"姓名: {person[0]}, 年龄: {person[1]}")

# 字典操作
scores = {
    "张三": 85,
    "李四": 92,
    "王五": 78
}
print(f"\n字典内容: {scores}")
print(f"李四的分数: {scores['李四']}")

# 方法调用
sum_result = add_numbers(10, 20)
print(f"\n10 + 20 = {sum_result}")

# 类和对象
person_obj = Person("张三", 28)
print(f"\n创建的人物对象: {person_obj.name}, {person_obj.age}岁")
print(f"问候: {person_obj.greet()}")

# 函数定义
def add_numbers(a, b):
    """计算两个数的和"""
    return a + b

# 类定义
class Person:
    """人员类"""
    
    def __init__(self, name, age):
        """初始化方法"""
        self.name = name
        self.age = age
    
    def greet(self):
        """问候方法"""
        return f"你好，我是{self.name}，今年{self.age}岁"
```

### 集合与数据结构快速示例

```python
# 列表 (List) - 有序可变序列
print("=== 列表操作 ===")
fruits = ["苹果", "香蕉", "橙子"]
print(f"初始列表: {fruits}")

# 添加元素
fruits.append("葡萄")  # 添加单个元素
fruits.extend(["西瓜", "芒果"])  # 添加多个元素
print(f"添加元素后: {fruits}")

# 插入元素
fruits.insert(1, "草莓")  # 在索引1处插入
print(f"插入元素后: {fruits}")

# 列表切片
print(f"切片 [1:4]: {fruits[1:4]}")  # 获取索引1到3的元素
print(f"切片 [:3]: {fruits[:3]}")  # 获取前3个元素
print(f"切片 [-2:]: {fruits[-2:]}")  # 获取最后2个元素

# 列表排序
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
sorted_numbers = sorted(numbers)
print(f"\n排序后的列表: {sorted_numbers}")

# 反向排序
reverse_numbers = sorted(numbers, reverse=True)
print(f"反向排序后的列表: {reverse_numbers}")

# 字典 (Dictionary) - 键值对
print("\n=== 字典操作 ===")
person = {
    "name": "张三",
    "age": 28,
    "city": "北京",
    "job": "工程师"
}
print(f"初始字典: {person}")

# 获取值
print(f"姓名: {person.get('name')}")
print(f"地址: {person.get('address', '未知')}")  # 使用默认值

# 添加/修改键值对
person["email"] = "zhangsan@example.com"  # 添加新键值对
person["age"] = 29  # 修改现有键值对
print(f"更新后的字典: {person}")

# 删除键值对
del person["city"]  # 删除指定键
job = person.pop("job")  # 弹出并返回值
print(f"删除后的字典: {person}")
print(f"弹出的值: {job}")

# 遍历字典
print("\n遍历字典键值对:")
for key, value in person.items():
    print(f"{key}: {value}")

# 集合 (Set) - 无序不可重复
print("\n=== 集合操作 ===")
colors = {"红色", "蓝色", "绿色", "红色"}  # 注意红色只保留一个
print(f"初始集合: {colors}")

# 添加元素
colors.add("黄色")
print(f"添加元素后: {colors}")

# 删除元素
colors.remove("蓝色")  # 如果元素不存在会抛出错误
print(f"删除元素后: {colors}")

colors.discard("紫色")  # 如果元素不存在不会抛出错误

# 集合运算
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
print(f"\n集合1: {set1}, 集合2: {set2}")
print(f"并集: {set1 | set2}")  # 或 set1.union(set2)
print(f"交集: {set1 & set2}")  # 或 set1.intersection(set2)
print(f"差集: {set1 - set2}")  # 或 set1.difference(set2)
print(f"对称差: {set1 ^ set2}")  # 或 set1.symmetric_difference(set2)

# 有序字典 (Python 3.7+ 普通字典已经保持插入顺序)
from collections import OrderedDict
od = OrderedDict()
od["one"] = 1
od["two"] = 2
od["three"] = 3
print(f"\n有序字典: {od}")

# 计数器
from collections import Counter
word_list = ["apple", "banana", "apple", "orange", "banana", "apple"]
counter = Counter(word_list)
print(f"\n单词计数: {counter}")
print(f"出现最多的单词: {counter.most_common(1)}")

# 双向队列
from collections import deque
dq = deque([1, 2, 3])
dq.append(4)  # 添加到右侧
dq.appendleft(0)  # 添加到左侧
print(f"\n双向队列: {dq}")
print(f"弹出右侧: {dq.pop()}")
print(f"弹出左侧: {dq.popleft()}")
print(f"操作后队列: {dq}")
```

### 文件操作快速示例

```python
# 写入文件
print("=== 写入文件 ===")
content = "这是第一行\n这是第二行\n这是第三行"

# 基本写入 (会覆盖现有文件)
with open("example.txt", "w", encoding="utf-8") as f:
    f.write(content)
print("文件写入成功")

# 读取文件 (全部读取)
print("\n=== 读取文件(全部) ===")
with open("example.txt", "r", encoding="utf-8") as f:
    read_content = f.read()
print(f"文件内容:\n{read_content}")

# 按行读取
print("\n=== 按行读取 ===")
with open("example.txt", "r", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        print(f"第{i}行: {line.strip()}")

# 按行读取到列表
print("\n=== 读取所有行到列表 ===")
with open("example.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
print(f"文件行数: {len(lines)}")
print(f"所有行: {[line.strip() for line in lines]}")

# 追加内容
print("\n=== 追加内容 ===")
additional_content = "\n这是追加的内容"
with open("example.txt", "a", encoding="utf-8") as f:
    f.write(additional_content)
print("内容追加成功")

# 验证追加结果
with open("example.txt", "r", encoding="utf-8") as f:
    updated_content = f.read()
print(f"\n追加后的文件内容:\n{updated_content}")

# 读取大文件 (按块读取)
print("\n=== 按块读取大文件 ===")
# 首先创建一个稍微大一点的文件用于演示
with open("large_file.txt", "w", encoding="utf-8") as f:
    for i in range(100):
        f.write(f"这是大文件的第{i+1}行\n")

# 按块读取
chunk_size = 100
with open("large_file.txt", "r", encoding="utf-8") as f:
    while True:
        chunk = f.read(chunk_size)
        if not chunk:
            break
        print(f"读取块: {chunk[:50]}...")  # 只显示前50个字符

# 二进制文件操作
print("\n=== 二进制文件操作 ===")
binary_data = b"\x00\x01\x02\x03\x04\x05"
with open("binary_file.bin", "wb") as f:
    f.write(binary_data)

with open("binary_file.bin", "rb") as f:
    read_binary = f.read()
print(f"读取的二进制数据: {read_binary}")

# 使用上下文管理器的高级文件操作
print("\n=== 使用上下文管理器的高级文件操作 ===")
# 同时打开多个文件
with open("example.txt", "r", encoding="utf-8") as f1, \
     open("output.txt", "w", encoding="utf-8") as f2:
    # 逐行读取并处理，然后写入另一个文件
    for line in f1:
        processed_line = line.strip().upper() + "\n"  # 将每行转换为大写
        f2.write(processed_line)

print("文件处理完成")

# 删除文件
import os
print("\n=== 删除文件 ===")
for file_to_remove in ["large_file.txt", "binary_file.bin", "output.txt"]:
    if os.path.exists(file_to_remove):
        os.remove(file_to_remove)
        print(f"删除文件: {file_to_remove}")
```

### 并发编程快速示例

```python
# 基本线程示例
import threading
import time
import concurrent.futures
from queue import Queue

print("=== 基本线程示例 ===")

def say_hello():
    time.sleep(1)
    print("Hello from thread!")

# 创建并启动线程
thread = threading.Thread(target=say_hello)
thread.start()
print("主线程继续执行")
thread.join()  # 等待线程完成
print("主线程结束")

# 线程池示例
print("\n=== 线程池示例 ===")

def process_task(task_id):
    print(f"开始处理任务 {task_id}")
    time.sleep(1)  # 模拟工作
    print(f"任务 {task_id} 处理完成")
    return f"任务 {task_id} 的结果"

# 创建线程池
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
    # 提交任务
    future_to_task = {executor.submit(process_task, i): i for i in range(1, 6)}
    
    # 获取结果
    for future in concurrent.futures.as_completed(future_to_task):
        task_id = future_to_task[future]
        try:
            result = future.result()
            print(f"任务 {task_id} 返回: {result}")
        except Exception as e:
            print(f"任务 {task_id} 发生异常: {e}")

# 线程安全和锁
print("\n=== 线程安全和锁 ===")

class Counter:
    def __init__(self):
        self.value = 0
        self.lock = threading.Lock()  # 创建锁
    
    def increment(self):
        with self.lock:  # 使用锁保护共享资源
            self.value += 1
    
    def get_value(self):
        with self.lock:
            return self.value

counter = Counter()

# 线程函数

def increment_counter(n):
    for _ in range(n):
        counter.increment()

# 创建多个线程
threads = []
for _ in range(10):
    thread = threading.Thread(target=increment_counter, args=(1000,))
    threads.append(thread)
    thread.start()

# 等待所有线程完成
for thread in threads:
    thread.join()

print(f"计数器最终值: {counter.get_value()}")

# 队列用于线程间通信
print("\n=== 线程队列通信 ===")

# 创建一个队列
message_queue = Queue()

# 生产者线程
def producer():
    for i in range(5):
        message = f"消息 {i}"
        message_queue.put(message)
        print(f"生产者: 发送 {message}")
        time.sleep(0.5)
    message_queue.put(None)  # 发送终止信号

# 消费者线程
def consumer():
    while True:
        message = message_queue.get()
        if message is None:
            break  # 收到终止信号，退出循环
        print(f"消费者: 收到 {message}")
        message_queue.task_done()  # 标记任务完成
        time.sleep(1)  # 模拟处理时间
    message_queue.task_done()  # 标记终止信号处理完成

# 启动线程
producer_thread = threading.Thread(target=producer)
consumer_thread = threading.Thread(target=consumer)

producer_thread.start()
consumer_thread.start()

# 等待队列处理完成
message_queue.join()

# 等待线程结束
producer_thread.join()
consumer_thread.join()

print("队列通信示例完成")

# 异步编程示例 (Python 3.7+)
print("\n=== 异步编程示例 ===")

import asyncio

async def async_task(task_id):
    print(f"异步任务 {task_id} 开始")
    await asyncio.sleep(1)  # 模拟异步IO操作
    print(f"异步任务 {task_id} 完成")
    return f"异步任务 {task_id} 的结果"

async def main():
    # 并行执行多个异步任务
    tasks = [async_task(i) for i in range(1, 4)]
    results = await asyncio.gather(*tasks)
    print(f"所有异步任务结果: {results}")

# 运行异步主函数
asyncio.run(main())
```

## 关键API速查表

### 1. 基本数据类型

| 类型 | 描述 | 示例 |
|------|------|------|
| `int` | 整数 | `x = 42` |
| `float` | 浮点数 | `x = 3.14159` |
| `complex` | 复数 | `x = 3 + 4j` |
| `bool` | 布尔值 | `x = True` |
| `str` | 字符串 | `x = "hello"` |
| `bytes` | 字节序列 | `x = b"hello"` |
| `list` | 列表（可变序列） | `x = [1, 2, 3]` |
| `tuple` | 元组（不可变序列） | `x = (1, 2, 3)` |
| `set` | 集合（无序不可重复） | `x = {1, 2, 3}` |
| `dict` | 字典（键值对） | `x = {"a": 1, "b": 2}` |

### 2. 字符串处理方法

| 方法 | 描述 | 示例 |
|------|------|------|
| `len(s)` | 获取字符串长度 | `len("hello")` → 5 |
| `s.lower()` | 转小写 | `"Hello".lower()` → "hello" |
| `s.upper()` | 转大写 | `"Hello".upper()` → "HELLO" |
| `s.strip()` | 去除首尾空白 | `"  hello  ".strip()` → "hello" |
| `s.lstrip()` | 去除左侧空白 | `"  hello".lstrip()` → "hello" |
| `s.rstrip()` | 去除右侧空白 | `"hello  ".rstrip()` → "hello" |
| `s.count(sub)` | 子串出现次数 | `"hello".count("l")` → 2 |
| `s.find(sub)` | 查找子串首次出现位置 | `"hello".find("l")` → 2 |
| `s.rfind(sub)` | 查找子串最后出现位置 | `"hello".rfind("l")` → 3 |
| `s.index(sub)` | 查找子串位置（不存在则抛出异常） | `"hello".index("l")` → 2 |
| `s.startswith(prefix)` | 是否以指定前缀开始 | `"hello".startswith("he")` → True |
| `s.endswith(suffix)` | 是否以指定后缀结束 | `"hello".endswith("lo")` → True |
| `s.replace(old, new)` | 替换子串 | `"hello".replace("ll", "xx")` → "hexxo" |
| `s.split(sep)` | 分割字符串 | `"a,b,c".split(",")` → ["a", "b", "c"] |
| `s.rsplit(sep)` | 从右侧开始分割 | `"a/b/c".rsplit("/")` → ["a", "b", "c"] |
| `s.join(iterable)` | 连接可迭代对象 | ",".join(["a", "b", "c"]) → "a,b,c" |
| `s.isalpha()` | 是否全是字母 | `"hello".isalpha()` → True |
| `s.isdigit()` | 是否全是数字 | `"123".isdigit()` → True |
| `s.isalnum()` | 是否全是字母或数字 | `"hello123".isalnum()` → True |
| `s.isspace()` | 是否全是空白字符 | `"   ".isspace()` → True |

### 3. 列表操作方法

| 方法 | 描述 | 示例 |
|------|------|------|
| `len(lst)` | 获取列表长度 | `len([1, 2, 3])` → 3 |
| `lst.append(x)` | 添加元素到末尾 | `[1, 2].append(3)` → [1, 2, 3] |
| `lst.extend(iterable)` | 添加多个元素到末尾 | `[1, 2].extend([3, 4])` → [1, 2, 3, 4] |
| `lst.insert(i, x)` | 在指定位置插入元素 | `[1, 3].insert(1, 2)` → [1, 2, 3] |
| `lst.remove(x)` | 移除第一个匹配的元素 | `[1, 2, 3].remove(2)` → [1, 3] |
| `lst.pop(i)` | 移除并返回指定位置的元素 | `[1, 2, 3].pop(1)` → 2, 列表变为 [1, 3] |
| `lst.clear()` | 清空列表 | `[1, 2, 3].clear()` → [] |
| `lst.index(x)` | 查找元素第一次出现的索引 | `[1, 2, 3, 2].index(2)` → 1 |
| `lst.count(x)` | 计算元素出现次数 | `[1, 2, 2, 3].count(2)` → 2 |
| `lst.sort()` | 原地排序 | `[3, 1, 2].sort()` → [1, 2, 3] |
| `lst.reverse()` | 原地反转 | `[1, 2, 3].reverse()` → [3, 2, 1] |
| `sorted(lst)` | 返回排序后的新列表 | `sorted([3, 1, 2])` → [1, 2, 3] |
| `reversed(lst)` | 返回反转后的迭代器 | `list(reversed([1, 2, 3]))` → [3, 2, 1] |

### 4. 字典操作方法

| 方法 | 描述 | 示例 |
|------|------|------|
| `len(d)` | 获取字典长度 | `len({"a": 1, "b": 2})` → 2 |
| `d.keys()` | 获取所有键 | `{"a": 1, "b": 2}.keys()` → dict_keys(['a', 'b']) |
| `d.values()` | 获取所有值 | `{"a": 1, "b": 2}.values()` → dict_values([1, 2]) |
| `d.items()` | 获取所有键值对 | `{"a": 1, "b": 2}.items()` → dict_items([('a', 1), ('b', 2)]) |
| `d.get(key, default)` | 获取键对应的值，不存在则返回默认值 | `{"a": 1}.get("b", 0)` → 0 |
| `d.setdefault(key, default)` | 如果键不存在则设置默认值 | `{"a": 1}.setdefault("b", 2)` → 2, 字典变为 {"a": 1, "b": 2} |
| `d.update(other)` | 使用另一个字典更新当前字典 | `{"a": 1}.update({"b": 2})` → {"a": 1, "b": 2} |
| `d.pop(key, default)` | 移除键并返回对应的值 | `{"a": 1, "b": 2}.pop("a")` → 1, 字典变为 {"b": 2} |
| `d.popitem()` | 移除并返回任意一个键值对 | `{"a": 1, "b": 2}.popitem()` → ('b', 2), 字典变为 {"a": 1} |
| `d.clear()` | 清空字典 | `{"a": 1}.clear()` → {} |

### 5. 集合操作方法

| 方法 | 描述 | 示例 |
|------|------|------|
| `len(s)` | 获取集合长度 | `len({1, 2, 3})` → 3 |
| `s.add(x)` | 添加元素 | `{1, 2}.add(3)` → {1, 2, 3} |
| `s.remove(x)` | 移除元素（不存在则抛出异常） | `{1, 2, 3}.remove(2)` → {1, 3} |
| `s.discard(x)` | 移除元素（不存在则忽略） | `{1, 2, 3}.discard(4)` → {1, 2, 3} |
| `s.pop()` | 移除并返回任意元素 | `{1, 2, 3}.pop()` → 1, 集合变为 {2, 3} |
| `s.clear()` | 清空集合 | `{1, 2, 3}.clear()` → set() |
| `s.union(t)` | 返回并集 | `{1, 2}.union({2, 3})` → {1, 2, 3} |
| `s.intersection(t)` | 返回交集 | `{1, 2}.intersection({2, 3})` → {2} |
| `s.difference(t)` | 返回差集 | `{1, 2, 3}.difference({2, 3, 4})` → {1} |
| `s.symmetric_difference(t)` | 返回对称差 | `{1, 2, 4}.symmetric_difference({2, 3})` → {1, 3, 4} |
| `s.issubset(t)` | 判断是否是子集 | `{1, 2}.issubset({1, 2, 3})` → True |
| `s.issuperset(t)` | 判断是否是超集 | `{1, 2, 3}.issuperset({1, 2})` → True |

### 6. 文件操作 (open函数)

| 模式 | 描述 | 示例 |
|------|------|------|
| `'r'` | 读取模式（默认） | `open('file.txt', 'r')` |
| `'w'` | 写入模式（覆盖现有文件） | `open('file.txt', 'w')` |
| `'x'` | 排他性创建模式（文件存在则失败） | `open('file.txt', 'x')` |
| `'a'` | 追加模式（添加到文件末尾） | `open('file.txt', 'a')` |
| `'b'` | 二进制模式 | `open('file.bin', 'rb')` |
| `'t'` | 文本模式（默认） | `open('file.txt', 'rt')` |
| `'+'` | 更新模式（读写） | `open('file.txt', 'r+')` |

### 7. 函数装饰器

| 装饰器 | 描述 | 示例 |
|--------|------|------|
| `@property` | 将方法转换为属性 | `@property`<br>`def get_value(self):`<br>    `return self._value` |
| `@staticmethod` | 定义静态方法 | `@staticmethod`<br>`def method():`<br>    `pass` |
| `@classmethod` | 定义类方法 | `@classmethod`<br>`def method(cls):`<br>    `pass` |
| `@functools.lru_cache` | 缓存函数结果 | `@lru_cache(maxsize=128)`<br>`def fib(n):`<br>    `pass` |
| `@functools.wraps(func)` | 保留原始函数的元数据 | `def decorator(func):`<br>    `@wraps(func)`<br>    `def wrapper(*args, **kwargs):`<br>        `return func(*args, **kwargs)`<br>    `return wrapper` |

### 8. 常用内置函数

| 函数 | 描述 | 示例 |
|------|------|------|
| `print(*objects)` | 打印对象 | `print("Hello")` |
| `input([prompt])` | 读取用户输入 | `name = input("请输入姓名: ")` |
| `len(s)` | 返回对象长度 | `len([1, 2, 3])` → 3 |
| `range(stop)` | 返回可迭代的整数序列 | `range(5)` → 0, 1, 2, 3, 4 |
| `range(start, stop, step)` | 返回指定范围的整数序列 | `range(1, 10, 2)` → 1, 3, 5, 7, 9 |
| `type(object)` | 返回对象类型 | `type(1)` → `<class 'int'>` |
| `isinstance(object, classinfo)` | 判断对象是否是指定类型的实例 | `isinstance(1, int)` → True |
| `id(object)` | 返回对象的唯一标识符 | `id(1)` |
| `abs(x)` | 返回绝对值 | `abs(-5)` → 5 |
| `min(*args, key=None)` | 返回最小值 | `min(1, 2, 3)` → 1 |
| `max(*args, key=None)` | 返回最大值 | `max(1, 2, 3)` → 3 |
| `sum(iterable, start=0)` | 求和 | `sum([1, 2, 3])` → 6 |
| `sorted(iterable, key=None, reverse=False)` | 返回排序后的列表 | `sorted([3, 1, 2])` → [1, 2, 3] |
| `reversed(seq)` | 返回反向迭代器 | `list(reversed([1, 2, 3]))` → [3, 2, 1] |
| `enumerate(iterable, start=0)` | 返回索引和值的迭代器 | `list(enumerate(["a", "b"]))` → [(0, "a"), (1, "b")] |
| `zip(*iterables)` | 聚合多个迭代器的元素 | `list(zip([1, 2], ["a", "b"]))` → [(1, "a"), (2, "b")] |
| `map(function, *iterables)` | 对可迭代对象的每个元素应用函数 | `list(map(str, [1, 2, 3]))` → ["1", "2", "3"] |
| `filter(function, iterable)` | 过滤可迭代对象的元素 | `list(filter(lambda x: x > 0, [-1, 0, 1]))` → [1] |
| `reduce(function, iterable, initializer)` | 累积应用函数到可迭代对象的元素 | `reduce(lambda x, y: x+y, [1, 2, 3])` → 6 |
| `any(iterable)` | 判断是否有任一元素为真 | `any([False, True, False])` → True |
| `all(iterable)` | 判断是否所有元素为真 | `all([True, True, False])` → False |
| `round(number, ndigits=None)` | 四舍五入 | `round(3.14159, 2)` → 3.14 |
| `divmod(a, b)` | 返回商和余数 | `divmod(7, 3)` → (2, 1) |
| `pow(x, y, z=None)` | 计算幂 | `pow(2, 3)` → 8 |
| `callable(object)` | 判断对象是否可调用 | `callable(print)` → True |

## 常见代码模板

### 1. 函数模板

```python
def function_name(param1, param2, *args, **kwargs):
    """函数文档字符串
    
    参数:
        param1: 参数1描述
        param2: 参数2描述
        *args: 位置可变参数
        **kwargs: 关键字可变参数
        
    返回:
        返回值描述
    """
    # 函数体
    result = param1 + param2
    return result

# 调用函数
result = function_name(1, 2, 3, 4, option="value")
```

### 2. 类模板

```python
class ClassName:
    """类文档字符串"""
    
    # 类变量
    class_var = "class value"
    
    def __init__(self, param1, param2):
        """初始化方法"""
        # 实例变量
        self.param1 = param1
        self.param2 = param2
    
    def instance_method(self):
        """实例方法"""
        return f"{self.param1} {self.param2}"
    
    @classmethod
    def class_method(cls):
        """类方法"""
        return cls.class_var
    
    @staticmethod
    def static_method():
        """静态方法"""
        return "This is a static method"
    
    @property
    def property_name(self):
        """属性"""
        return self._property_value
    
    @property_name.setter
    def property_name(self, value):
        """属性设置器"""
        self._property_value = value

# 创建实例
obj = ClassName("value1", "value2")
```

### 3. 异常处理

```python
try:
    # 可能抛出异常的代码
    result = 1 / 0
except ZeroDivisionError:
    # 捕获特定异常
    print("除以零错误")
except (TypeError, ValueError) as e:
    # 捕获多个异常
    print(f"类型或值错误: {e}")
except Exception as e:
    # 捕获所有其他异常
    print(f"发生错误: {e}")
else:
    # 如果没有异常发生，则执行
    print("计算成功")
finally:
    # 无论是否发生异常都会执行
    print("清理资源")
```

### 4. 文件读写上下文管理器

```python
# 读取文件
with open("input.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)

# 写入文件
with open("output.txt", "w", encoding="utf-8") as f:
    f.write("Hello, World!")

# 同时打开多个文件
with open("input.txt", "r", encoding="utf-8") as f_in, \
     open("output.txt", "w", encoding="utf-8") as f_out:
    for line in f_in:
        # 处理每行数据
        processed_line = line.strip().upper() + "\n"
        f_out.write(processed_line)
```

### 5. 命令行参数解析 (argparse)

```python
import argparse

# 创建解析器
parser = argparse.ArgumentParser(description="程序描述")

# 添加参数
parser.add_argument("name", help="用户名")
parser.add_argument("--age", type=int, default=18, help="年龄")
parser.add_argument("--verbose", action="store_true", help="是否显示详细信息")

# 解析参数
args = parser.parse_args()

# 使用参数
print(f"Hello, {args.name}!")
if args.verbose:
    print(f"年龄: {args.age}")
```

### 6. 上下文管理器

```python
# 使用类定义上下文管理器
class FileContext:
    def __init__(self, filename, mode="r"):
        self.filename = filename
        self.mode = mode
    
    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.file.close()
        # 返回True可以抑制异常
        return False

# 使用上下文管理器
with FileContext("example.txt", "r") as f:
    content = f.read()

# 使用contextlib模块的contextmanager装饰器
from contextlib import contextmanager

@contextmanager
def file_context(filename, mode="r"):
    file = open(filename, mode)
    try:
        yield file
    finally:
        file.close()

# 使用装饰器定义的上下文管理器
with file_context("example.txt", "r") as f:
    content = f.read()
```

## 开发建议

1. **代码风格**：
   - 遵循PEP 8规范
   - 使用有意义的变量名和函数名
   - 保持适当的缩进和空行
   - 添加必要的文档字符串

2. **异常处理**：
   - 捕获具体异常而非通用Exception
   - 提供有意义的错误信息
   - 使用上下文管理器确保资源正确释放
   - 避免空的except块

3. **性能优化**：
   - 避免在循环中使用+拼接字符串，使用join()或格式化字符串
   - 使用生成器表达式而不是列表推导式处理大数据集
   - 适当使用缓存
   - 避免不必要的对象创建

4. **并发编程**：
   - 对于I/O密集型任务，使用线程或异步编程
   - 对于CPU密集型任务，使用多进程
   - 避免使用共享可变状态
   - 使用线程安全的同步原语

5. **最佳实践**：
   - 编写单元测试
   - 避免魔法数字
   - 使用类型提示提高代码可读性
   - 使用虚拟环境管理依赖
   - 使用包管理工具如pip管理依赖版本