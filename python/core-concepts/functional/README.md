# Python函数式编程知识点

## 核心概念速查

### 1. 函数式编程基础概念
- **定义**：一种编程范式，将计算视为函数的求值，避免改变状态和可变数据
- **核心原则**：
  - 不可变性（Immutability）
  - 纯函数（Pure Functions）
  - 避免副作用（No Side Effects）
  - 函数是一等公民（First-Class Functions）

### 2. 纯函数与副作用
```python
# 纯函数示例 - 相同输入总是产生相同输出，无副作用
def add(a, b):
    return a + b

def multiply_list(lst, factor):
    # 返回新列表而不是修改原列表
    return [x * factor for x in lst]

# 非纯函数示例 - 有副作用
counter = 0

def increment_counter():  # 依赖外部状态
    global counter
    counter += 1
    return counter

def print_and_return(value):  # 产生I/O副作用
    print(f"Value is: {value}")
    return value
```

### 3. 高阶函数
```python
# 函数作为参数传递
def apply_operation(func, x, y):
    return func(x, y)

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

result1 = apply_operation(add, 5, 3)       # 8
result2 = apply_operation(multiply, 5, 3)  # 15

# 函数作为返回值
def create_multiplier(factor):
    def multiplier(x):
        return x * factor
    return multiplier

double = create_multiplier(2)
triple = create_multiplier(3)

print(double(5))  # 10
print(triple(5))  # 15
```

### 4. 内置高阶函数

#### map() 函数
```python
# map(function, iterable) - 对可迭代对象的每个元素应用函数
numbers = [1, 2, 3, 4, 5]

# 使用lambda表达式
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# 使用普通函数
def square(x):
    return x ** 2

squared2 = list(map(square, numbers))
print(squared2)  # [1, 4, 9, 16, 25]

# 多个可迭代对象
numbers1 = [1, 2, 3]
numbers2 = [4, 5, 6]
sums = list(map(lambda x, y: x + y, numbers1, numbers2))
print(sums)  # [5, 7, 9]
```

#### filter() 函数
```python
# filter(function, iterable) - 过滤可迭代对象中满足条件的元素
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 过滤偶数
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4, 6, 8, 10]

# 过滤长度大于3的字符串
words = ["apple", "cat", "dog", "elephant", "fish"]
long_words = list(filter(lambda word: len(word) > 3, words))
print(long_words)  # ['apple', 'elephant', 'fish']

# 过滤真值
values = [0, 1, False, True, "", "hello", [], [1, 2]]
truthy_values = list(filter(None, values))  # None作为函数时过滤假值
print(truthy_values)  # [1, True, 'hello', [1, 2]]
```

#### reduce() 函数
```python
from functools import reduce

# reduce(function, iterable[, initializer]) - 对可迭代对象进行累积计算
numbers = [1, 2, 3, 4, 5]

# 计算乘积
product = reduce(lambda x, y: x * y, numbers)
print(product)  # 120

# 计算累加和（带初始值）
sum_with_init = reduce(lambda x, y: x + y, numbers, 10)
print(sum_with_init)  # 25 (10 + 1 + 2 + 3 + 4 + 5)

# 找最大值
max_value = reduce(lambda x, y: x if x > y else y, numbers)
print(max_value)  # 5
```

### 5. Lambda表达式
```python
# lambda 参数: 表达式
# 简单lambda函数
square = lambda x: x ** 2
print(square(5))  # 25

# 带多个参数的lambda
add = lambda x, y: x + y
print(add(3, 4))  # 7

# 带条件表达式的lambda
max_lambda = lambda x, y: x if x > y else y
print(max_lambda(10, 5))  # 10

# 在高阶函数中使用lambda
students = [('Alice', 85), ('Bob', 90), ('Charlie', 78)]
# 按分数排序
sorted_students = sorted(students, key=lambda student: student[1])
print(sorted_students)  # [('Charlie', 78), ('Alice', 85), ('Bob', 90)]
```

### 6. 列表推导式 vs 函数式方法
```python
# 传统方法
numbers = [1, 2, 3, 4, 5]
squares = []
for n in numbers:
    squares.append(n ** 2)

# 列表推导式
squares = [n ** 2 for n in numbers]

# 函数式方法
squares = list(map(lambda x: x ** 2, numbers))

# 带条件的列表推导式
even_squares = [n ** 2 for n in numbers if n % 2 == 0]

# 函数式方法实现相同功能
even_squares = list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, numbers)))
```

### 7. 闭包（Closures）
```python
# 闭包是一个函数以及其捕获的外部作用域中的变量
def outer_function(msg):
    def inner_function():
        print(msg)  # 捕获外部变量msg
    return inner_function

hi_func = outer_function('Hi')
hello_func = outer_function('Hello')

hi_func()     # 输出: Hi
hello_func()  # 输出: Hello

# 实际应用：计数器
def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter

counter1 = make_counter()
counter2 = make_counter()

print(counter1())  # 1
print(counter1())  # 2
print(counter2())  # 1 (独立的闭包)
```

### 8. 装饰器（Decorators）
```python
# 装饰器本质上是一个接受函数作为参数并返回函数的高阶函数
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("函数执行前的操作")
        result = func(*args, **kwargs)
        print("函数执行后的操作")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    print(f"Hello, {name}!")

say_hello("Alice")
# 输出:
# 函数执行前的操作
# Hello, Alice!
# 函数执行后的操作

# 带参数的装饰器
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hi, {name}!")

greet("Bob")
# 输出:
# Hi, Bob!
# Hi, Bob!
# Hi, Bob!
```

### 9. 不可变性和数据结构
```python
# 使用不可变数据结构
from collections import namedtuple
from typing import NamedTuple

# namedtuple创建不可变对象
Point = namedtuple('Point', ['x', 'y'])
p1 = Point(1, 2)
p2 = p1._replace(x=3)  # 创建新对象而不是修改原对象

print(p1)  # Point(x=1, y=2)
print(p2)  # Point(x=3, y=2)

# 使用NamedTuple (推荐，支持类型提示)
class Person(NamedTuple):
    name: str
    age: int

person = Person("Alice", 30)
# person.age = 31  # 会报错，因为是不可变的

# 使用tuple而不是list进行不可变序列操作
immutable_data = (1, 2, 3, 4, 5)
# immutable_data[0] = 10  # 会报错

# 使用frozenset而不是set
immutable_set = frozenset([1, 2, 3, 4, 5])
```

### 10. 函数式编程工具库
```python
# itertools模块提供高效的迭代器函数
import itertools

# chain - 连接多个可迭代对象
list1 = [1, 2, 3]
list2 = [4, 5, 6]
chained = list(itertools.chain(list1, list2))
print(chained)  # [1, 2, 3, 4, 5, 6]

# combinations - 生成组合
items = ['A', 'B', 'C']
combinations = list(itertools.combinations(items, 2))
print(combinations)  # [('A', 'B'), ('A', 'C'), ('B', 'C')]

# accumulate - 累积运算
numbers = [1, 2, 3, 4, 5]
accumulated = list(itertools.accumulate(numbers))
print(accumulated)  # [1, 3, 6, 10, 15]

# operator模块提供高效的运算函数
import operator
from functools import reduce

numbers = [1, 2, 3, 4, 5]
product = reduce(operator.mul, numbers)  # 比lambda x, y: x * y更高效
print(product)  # 120

# 使用operator.attrgetter和itemgetter进行排序
students = [('Alice', 85), ('Bob', 90), ('Charlie', 78)]
sorted_by_grade = sorted(students, key=operator.itemgetter(1))
print(sorted_by_grade)  # [('Charlie', 78), ('Alice', 85), ('Bob', 90)]
```

## 常见面试问题

### 1. 什么是纯函数？为什么它们很重要？
答：纯函数是满足以下条件的函数：
1. 相同的输入总是产生相同的输出
2. 没有副作用（不修改外部状态，不进行I/O操作等）

```python
# 纯函数示例
def calculate_tax(price, tax_rate):
    return price * tax_rate

# 非纯函数示例
global_counter = 0

def increment_and_get():
    global global_counter
    global_counter += 1  # 修改外部状态
    return global_counter

import random

def random_number():  # 相同输入不同输出
    return random.randint(1, 100)
```

纯函数的重要性：
- **可预测性**：容易推理和测试
- **可缓存性**：结果可以被缓存（记忆化）
- **并行安全性**：不会产生竞态条件
- **可重用性**：不依赖外部状态

### 2. map、filter和reduce有什么区别？
答：
- **map**：对可迭代对象的每个元素应用函数，返回同样大小的新序列
- **filter**：根据条件过滤可迭代对象中的元素，返回符合条件的元素组成的新序列
- **reduce**：对可迭代对象进行累积计算，最终返回单一值

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]

# map - 转换每个元素
squared = list(map(lambda x: x**2, numbers))  # [1, 4, 9, 16, 25]

# filter - 过滤元素
evens = list(filter(lambda x: x % 2 == 0, numbers))  # [2, 4]

# reduce - 累积计算
sum_all = reduce(lambda x, y: x + y, numbers)  # 15
```

### 3. Lambda表达式适用于什么场景？
答：Lambda表达式适用于：
1. 简单的一次性函数
2. 作为高阶函数的参数
3. 短小精悍的回调函数

```python
# 适合作为lambda的场景
students = [('Alice', 85), ('Bob', 90), ('Charlie', 78)]

# 排序
sorted_students = sorted(students, key=lambda x: x[1])

# 过滤
high_performers = list(filter(lambda x: x[1] > 80, students))

# 映射
names = list(map(lambda x: x[0], students))

# 不适合作为lambda的场景（应该使用普通函数）
def complex_business_logic(data):
    # 复杂的业务逻辑
    result = preprocess(data)
    result = apply_rules(result)
    result = postprocess(result)
    return result
```

### 4. 什么是闭包？如何使用？
答：闭包是一个函数以及其捕获的外部作用域中的变量。

```python
def create_multiplier(n):
    def multiplier(x):
        return x * n  # 捕获外部变量n
    return multiplier

# 创建不同的乘法器
double = create_multiplier(2)
triple = create_multiplier(3)

print(double(5))   # 10
print(triple(5))   # 15

# 闭包的实际应用：配置函数
def create_validator(min_length, special_chars_required=True):
    def validate(password):
        if len(password) < min_length:
            return False
        if special_chars_required and not any(c in '!@#$%^&*' for c in password):
            return False
        return True
    return validate

password_validator = create_validator(8)
print(password_validator("mypassword"))      # False (缺少特殊字符)
print(password_validator("mypassword!"))     # True
```

### 5. 函数式编程与面向对象编程有何区别？
答：两者的主要区别：

| 特性 | 函数式编程 | 面向对象编程 |
|------|------------|--------------|
| 数据处理 | 不可变数据 | 可变对象状态 |
| 代码组织 | 函数组合 | 类和对象 |
| 状态管理 | 避免状态 | 通过对象封装状态 |
| 重点 | 数据转换 | 数据和行为封装 |

```python
# 函数式编程风格
def calculate_total_price(items, tax_rate):
    subtotal = sum(item['price'] * item['quantity'] for item in items)
    return subtotal * (1 + tax_rate)

# 面向对象编程风格
class ShoppingCart:
    def __init__(self):
        self.items = []
        self.tax_rate = 0.08
    
    def add_item(self, name, price, quantity):
        self.items.append({'name': name, 'price': price, 'quantity': quantity})
    
    def calculate_total(self):
        subtotal = sum(item['price'] * item['quantity'] for item in self.items)
        return subtotal * (1 + self.tax_rate)
```

## 最佳实践

### 1. 优先使用列表推导式而非map/filter
```python
# 推荐：列表推导式
squares = [x**2 for x in range(10)]
even_squares = [x**2 for x in range(10) if x % 2 == 0]

# 不推荐：map/filter链
squares = list(map(lambda x: x**2, range(10)))
even_squares = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, range(10))))

# 但对于复杂的转换逻辑，map可能更清晰
def complex_transform(item):
    # 复杂的转换逻辑
    return transformed_item

result = list(map(complex_transform, data))
```

### 2. 合理使用functools工具
```python
from functools import partial, reduce, lru_cache

# partial - 固定部分参数创建新函数
def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
cube = partial(power, exponent=3)

print(square(4))  # 16
print(cube(3))    # 27

# lru_cache - 函数结果缓存（适用于纯函数）
@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# 计算斐波那契数列会显著提速
print(fibonacci(100))
```

### 3. 使用operator模块提高性能
```python
import operator
from functools import reduce

# 使用operator比lambda更高效
numbers = [1, 2, 3, 4, 5]

# 推荐
product = reduce(operator.mul, numbers)
is_equal = operator.eq(5, 5)

# 不推荐
product = reduce(lambda x, y: x * y, numbers)
is_equal = (lambda x, y: x == y)(5, 5)
```

### 4. 避免过度函数嵌套
```python
# 避免过深的嵌套
def process_data(data):
    # 不好的做法 - 过深嵌套
    return list(map(
        lambda x: x.upper(),
        filter(
            lambda x: len(x) > 3,
            map(
                lambda x: x.strip(),
                filter(
                    lambda x: isinstance(x, str),
                    data
                )
            )
        )
    ))

# 更好的做法 - 分步处理或使用列表推导式
def process_data_better(data):
    strings = [item for item in data if isinstance(item, str)]
    stripped = [s.strip() for s in strings]
    long_strings = [s for s in stripped if len(s) > 3]
    uppercased = [s.upper() for s in long_strings]
    return uppercased

# 或者使用管道操作符（Python 3.8+）
from functools import reduce

def pipe(data, *functions):
    return reduce(lambda value, func: func(value), functions, data)

process = pipe(
    lambda data: [item for item in data if isinstance(item, str)],
    lambda strings: [s.strip() for s in strings],
    lambda stripped: [s for s in stripped if len(s) > 3],
    lambda long_strings: [s.upper() for s in long_strings]
)
```

### 5. 适当使用不可变数据结构
```python
# 使用namedtuple代替类（适用于简单数据容器）
from collections import namedtuple

# 推荐用于简单数据结构
Point = namedtuple('Point', ['x', 'y'])
p1 = Point(1, 2)
p2 = p1._replace(x=3)  # 创建新实例而不是修改

# 使用typing.NamedTuple（支持类型提示）
from typing import NamedTuple

class Person(NamedTuple):
    name: str
    age: int
    email: str

# 使用dataclass（适用于需要默认值或稍复杂的数据结构）
from dataclasses import dataclass

@dataclass(frozen=True)  # frozen=True使其不可变
class ImmutablePerson:
    name: str
    age: int
    email: str = ""
```

## 快速入门提示

1. **从基础开始**：
   ```python
   # 理解map, filter, reduce
   numbers = [1, 2, 3, 4, 5]
   
   # map - 转换
   doubled = list(map(lambda x: x * 2, numbers))
   
   # filter - 过滤
   evens = list(filter(lambda x: x % 2 == 0, numbers))
   
   # reduce - 累积
   from functools import reduce
   total = reduce(lambda x, y: x + y, numbers)
   ```

2. **练习Lambda表达式**：
   ```python
   # 从简单开始
   square = lambda x: x ** 2
   add = lambda x, y: x + y
   
   # 逐渐复杂
   sort_by_second = lambda pair: pair[1]
   conditional = lambda x: x if x > 0 else 0
   ```

3. **掌握列表推导式**：
   ```python
   # 基础
   squares = [x**2 for x in range(10)]
   
   # 带条件
   evens = [x for x in range(10) if x % 2 == 0]
   
   # 嵌套
   matrix = [[i*j for j in range(3)] for i in range(3)]
   ```

4. **学习functools模块**：
   ```python
   from functools import partial, reduce, lru_cache, wraps
   
   # partial - 固定参数
   def multiply(x, y):
       return x * y
       
   double = partial(multiply, 2)
   ```

5. **实践项目**：
   - 使用函数式编程处理数据清洗任务
   - 实现简单的MapReduce模式
   - 使用装饰器实现缓存、计时等功能
   - 使用高阶函数重构面向对象代码