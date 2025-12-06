# Python设计模式知识点

## 核心概念速查

### 1. 设计模式概述
- **定义**：在软件设计中，针对特定问题的可重用解决方案
- **目的**：
  - 提高代码可维护性
  - 增强代码可读性
  - 促进团队协作
  - 提高开发效率
- **三大类型**：
  - **创建型模式**：处理对象创建机制
  - **结构型模式**：处理类或对象的组合
  - **行为型模式**：处理对象间职责分配和通信

### 2. 设计模式分类

#### 创建型模式
- **单例模式**：确保一个类只有一个实例
- **工厂模式**：创建对象而不暴露创建逻辑
- **抽象工厂模式**：创建一系列相关或依赖对象
- **建造者模式**：构建复杂对象
- **原型模式**：通过复制现有实例创建对象

#### 结构型模式
- **适配器模式**：使不兼容接口能够协同工作
- **桥接模式**：将抽象部分与实现部分分离
- **组合模式**：将对象组合成树形结构
- **装饰器模式**：动态地给对象添加新功能
- **外观模式**：为复杂子系统提供简单接口
- **享元模式**：通过共享减少内存使用
- **代理模式**：为其他对象提供代理或占位符

#### 行为型模式
- **责任链模式**：将请求沿着处理者链传递
- **命令模式**：将请求封装为对象
- **解释器模式**：定义语言的文法表示
- **迭代器模式**：顺序访问集合对象元素
- **中介者模式**：定义对象间通信方式
- **备忘录模式**：在不破坏封装性的前提下捕获对象状态
- **观察者模式**：定义对象间一对多依赖关系
- **状态模式**：允许对象在内部状态改变时改变行为
- **策略模式**：定义算法族并使它们可互换
- **模板方法模式**：定义算法骨架，子类可重定义某些步骤
- **访问者模式**：在不修改元素类的前提下定义作用于元素的新操作

### 3. Python特性与设计模式

#### 装饰器与设计模式
```python
# 装饰器模式的Python实现
from functools import wraps

def logged(func):
    """日志装饰器"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args: {args}, kwargs: {kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned: {result}")
        return result
    return wrapper

def timed(func):
    """计时装饰器"""
    import time
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

# 使用装饰器
@logged
@timed
def calculate(x, y):
    """计算两个数的和"""
    return x + y

# 装饰器工厂
def retry(max_attempts=3, delay=1):
    """重试装饰器工厂"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts == max_attempts:
                        raise e
                    print(f"Attempt {attempts} failed: {e}. Retrying in {delay} seconds...")
                    import time
                    time.sleep(delay)
        return wrapper
    return decorator

@retry(max_attempts=3, delay=2)
def unreliable_function():
    """不稳定函数"""
    import random
    if random.random() < 0.7:
        raise Exception("Random failure")
    return "Success"
```

#### 上下文管理器与设计模式
```python
# 策略模式与上下文管理器结合
from contextlib import contextmanager
import time

class TimerStrategy:
    """计时策略基类"""
    def start(self):
        raise NotImplementedError
    
    def stop(self):
        raise NotImplementedError

class WallClockTimer(TimerStrategy):
    """墙上时钟计时器"""
    def __init__(self):
        self.start_time = None
        self.end_time = None
    
    def start(self):
        self.start_time = time.time()
    
    def stop(self):
        self.end_time = time.time()
        return self.end_time - self.start_time

class CPUTimer(TimerStrategy):
    """CPU时钟计时器"""
    def __init__(self):
        self.start_time = None
        self.end_time = None
    
    def start(self):
        self.start_time = time.process_time()
    
    def stop(self):
        self.end_time = time.process_time()
        return self.end_time - self.start_time

@contextmanager
def timer(strategy: TimerStrategy):
    """计时上下文管理器"""
    strategy.start()
    try:
        yield strategy
    finally:
        elapsed = strategy.stop()
        print(f"Elapsed time: {elapsed:.4f} seconds")

# 使用示例
with timer(WallClockTimer()) as t:
    time.sleep(1)  # 模拟耗时操作

with timer(CPUTimer()) as t:
    # CPU密集型操作
    sum(range(1000000))
```

## 常见面试问题

### 1. 单例模式的不同实现方式及优缺点？
答：单例模式确保一个类只有一个实例，并提供全局访问点：

```python
# 1. 使用__new__方法实现单例
class Singleton:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        # 确保初始化只执行一次
        if not hasattr(self, 'initialized'):
            self.initialized = True
            # 初始化代码

# 2. 使用装饰器实现单例
def singleton(cls):
    """单例装饰器"""
    instances = {}
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get_instance

@singleton
class DatabaseConnection:
    def __init__(self):
        self.connection = "Connected to database"

# 3. 使用元类实现单例
class SingletonMeta(type):
    """单例元类"""
    _instances = {}
    
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

class Logger(metaclass=SingletonMeta):
    def __init__(self):
        self.logs = []
    
    def log(self, message):
        self.logs.append(message)

# 4. 使用模块实现单例（Python特有）
# singleton_module.py
class _Singleton:
    def __init__(self):
        self.value = 0
    
    def increment(self):
        self.value += 1

instance = _Singleton()

# 使用时：from singleton_module import instance

# 5. 线程安全的单例
import threading

class ThreadSafeSingleton:
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                # 双重检查锁定
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

# 各种实现方式的比较：
"""
1. __new__方法：
   - 优点：简单直观
   - 缺点：继承时需要注意

2. 装饰器：
   - 优点：使用简单，不影响类的定义
   - 缺点：对继承的支持有限

3. 元类：
   - 优点：功能强大，真正的类级别单例
   - 缺点：复杂，不易理解

4. 模块：
   - 优点：Python天然支持，简单可靠
   - 缺点：不够面向对象

5. 线程安全：
   - 优点：适用于多线程环境
   - 缺点：性能开销
"""
```

### 2. 工厂模式和抽象工厂模式有什么区别？
答：工厂模式和抽象工厂模式都是创建型模式，但用途不同：

```python
# 简单工厂模式
class Animal:
    """动物基类"""
    def speak(self):
        raise NotImplementedError

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

class AnimalFactory:
    """动物工厂"""
    @staticmethod
    def create_animal(animal_type):
        if animal_type == "dog":
            return Dog()
        elif animal_type == "cat":
            return Cat()
        else:
            raise ValueError(f"Unknown animal type: {animal_type}")

# 使用示例
dog = AnimalFactory.create_animal("dog")
print(dog.speak())  # Woof!

# 工厂方法模式
from abc import ABC, abstractmethod

class AnimalFactory(ABC):
    """抽象工厂"""
    @abstractmethod
    def create_animal(self):
        pass

class DogFactory(AnimalFactory):
    def create_animal(self):
        return Dog()

class CatFactory(AnimalFactory):
    def create_animal(self):
        return Cat()

# 使用示例
factory = DogFactory()
dog = factory.create_animal()
print(dog.speak())  # Woof!

# 抽象工厂模式
class AbstractFactory(ABC):
    """抽象工厂接口"""
    @abstractmethod
    def create_animal(self):
        pass
    
    @abstractmethod
    def create_food(self):
        pass

class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass

class Food(ABC):
    @abstractmethod
    def prepare(self):
        pass

# 具体产品
class Dog(Animal):
    def speak(self):
        return "Woof!"

class DogFood(Food):
    def prepare(self):
        return "Preparing dog food"

class Cat(Animal):
    def speak(self):
        return "Meow!"

class CatFood(Food):
    def prepare(self):
        return "Preparing cat food"

# 具体工厂
class DogFactory(AbstractFactory):
    def create_animal(self):
        return Dog()
    
    def create_food(self):
        return DogFood()

class CatFactory(AbstractFactory):
    def create_animal(self):
        return Cat()
    
    def create_food(self):
        return CatFood()

# 使用示例
def create_pet(factory: AbstractFactory):
    animal = factory.create_animal()
    food = factory.create_food()
    print(animal.speak())
    print(food.prepare())

# 创建狗狗套餐
dog_factory = DogFactory()
create_pet(dog_factory)

# 创建猫咪套餐
cat_factory = CatFactory()
create_pet(cat_factory)

# 区别总结：
"""
1. 简单工厂模式：
   - 一个工厂类创建多种产品
   - 违反开闭原则（添加新产品需要修改工厂类）

2. 工厂方法模式：
   - 定义创建产品对象的接口，但由子类决定实例化哪个类
   - 符合开闭原则

3. 抽象工厂模式：
   - 提供一个创建一系列相关或相互依赖对象的接口
   - 强调产品族的概念
"""
```

### 3. 装饰器模式与Python装饰器有什么关系？
答：装饰器模式是一种结构型设计模式，而Python装饰器是语言特性，两者密切相关：

```python
# 传统装饰器模式实现
class Component:
    """组件接口"""
    def operation(self):
        pass

class ConcreteComponent(Component):
    """具体组件"""
    def operation(self):
        return "ConcreteComponent"

class Decorator(Component):
    """装饰器基类"""
    def __init__(self, component):
        self._component = component
    
    def operation(self):
        return self._component.operation()

class ConcreteDecoratorA(Decorator):
    """具体装饰器A"""
    def operation(self):
        return f"ConcreteDecoratorA({self._component.operation()})"

class ConcreteDecoratorB(Decorator):
    """具体装饰器B"""
    def operation(self):
        return f"ConcreteDecoratorB({self._component.operation()})"

# 使用传统装饰器模式
component = ConcreteComponent()
decorator_a = ConcreteDecoratorA(component)
decorator_b = ConcreteDecoratorB(decorator_a)
print(decorator_b.operation())  # ConcreteDecoratorB(ConcreteDecoratorA(ConcreteComponent))

# Python装饰器实现相同功能
def decorator_a(func):
    """装饰器A"""
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return f"DecoratorA({result})"
    return wrapper

def decorator_b(func):
    """装饰器B"""
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return f"DecoratorB({result})"
    return wrapper

@decorator_b
@decorator_a
def concrete_component():
    """具体组件"""
    return "ConcreteComponent"

print(concrete_component())  # DecoratorB(DecoratorA(ConcreteComponent))

# 更复杂的装饰器模式示例
from functools import wraps

class Coffee:
    """咖啡基类"""
    def cost(self):
        return 2.0
    
    def description(self):
        return "Coffee"

class Milk:
    """牛奶装饰器"""
    def __init__(self, coffee):
        self._coffee = coffee
    
    def cost(self):
        return self._coffee.cost() + 0.5
    
    def description(self):
        return f"{self._coffee.description()} with Milk"

class Sugar:
    """糖装饰器"""
    def __init__(self, coffee):
        self._coffee = coffee
    
    def cost(self):
        return self._coffee.cost() + 0.2
    
    def description(self):
        return f"{self._coffee.description()} with Sugar"

# 使用类装饰器
coffee = Coffee()
coffee_with_milk = Milk(coffee)
coffee_with_milk_and_sugar = Sugar(coffee_with_milk)
print(f"{coffee_with_milk_and_sugar.description()}: ${coffee_with_milk_and_sugar.cost()}")

# 使用Python装饰器实现
def add_milk(coffee_func):
    @wraps(coffee_func)
    def wrapper(*args, **kwargs):
        result = coffee_func(*args, **kwargs)
        return {
            'description': f"{result['description']} with Milk",
            'cost': result['cost'] + 0.5
        }
    return wrapper

def add_sugar(coffee_func):
    @wraps(coffee_func)
    def wrapper(*args, **kwargs):
        result = coffee_func(*args, **kwargs)
        return {
            'description': f"{result['description']} with Sugar",
            'cost': result['cost'] + 0.2
        }
    return wrapper

@add_sugar
@add_milk
def make_coffee():
    return {'description': 'Coffee', 'cost': 2.0}

coffee = make_coffee()
print(f"{coffee['description']}: ${coffee['cost']}")
```

### 4. 观察者模式在Python中的实现？
答：观察者模式定义了对象间的一对多依赖关系，当一个对象状态改变时，所有依赖它的对象都会得到通知：

```python
# 传统观察者模式实现
from abc import ABC, abstractmethod

class Observer(ABC):
    """观察者接口"""
    @abstractmethod
    def update(self, subject):
        pass

class Subject(ABC):
    """主题接口"""
    def __init__(self):
        self._observers = []
    
    def attach(self, observer: Observer):
        """附加观察者"""
        self._observers.append(observer)
    
    def detach(self, observer: Observer):
        """分离观察者"""
        self._observers.remove(observer)
    
    def notify(self):
        """通知所有观察者"""
        for observer in self._observers:
            observer.update(self)

class NewsAgency(Subject):
    """新闻机构（具体主题）"""
    def __init__(self):
        super().__init__()
        self._news = ""
    
    @property
    def news(self):
        return self._news
    
    @news.setter
    def news(self, value):
        self._news = value
        self.notify()  # 新闻更新时通知所有观察者

class NewsChannel(Observer):
    """新闻频道（具体观察者）"""
    def __init__(self, name):
        self.name = name
    
    def update(self, subject: NewsAgency):
        print(f"{self.name} received news: {subject.news}")

# 使用示例
agency = NewsAgency()
channel1 = NewsChannel("CNN")
channel2 = NewsChannel("BBC")

agency.attach(channel1)
agency.attach(channel2)

agency.news = "Breaking news: Python 4.0 released!"  # 通知所有观察者

# 使用Python内置观察者模式（信号机制）
from typing import Callable, List

class Signal:
    """信号类"""
    def __init__(self):
        self._receivers: List[Callable] = []
    
    def connect(self, receiver: Callable):
        """连接接收者"""
        self._receivers.append(receiver)
    
    def disconnect(self, receiver: Callable):
        """断开接收者"""
        if receiver in self._receivers:
            self._receivers.remove(receiver)
    
    def emit(self, *args, **kwargs):
        """发射信号"""
        for receiver in self._receivers:
            receiver(*args, **kwargs)

class UserModel:
    """用户模型"""
    def __init__(self):
        self.username = ""
        self.on_username_changed = Signal()
    
    @property
    def username(self):
        return self._username
    
    @username.setter
    def username(self, value):
        old_value = getattr(self, '_username', None)
        self._username = value
        if old_value != value:
            self.on_username_changed.emit(self, old_value, value)

def user_changed_handler(user, old_name, new_name):
    """用户更改处理函数"""
    print(f"User '{old_name}' changed name to '{new_name}'")

# 使用示例
user = UserModel()
user.on_username_changed.connect(user_changed_handler)
user.username = "Alice"  # 触发信号
user.username = "Bob"    # 触发信号

# 使用Python的@property和descriptor实现观察者模式
class ObservableProperty:
    """可观察属性"""
    def __init__(self, initial_value=None):
        self._value = initial_value
        self._observers = []
    
    def __get__(self, obj, objtype=None):
        return self._value
    
    def __set__(self, obj, value):
        old_value = self._value
        self._value = value
        self._notify_observers(obj, old_value, value)
    
    def observe(self, callback):
        """添加观察者"""
        self._observers.append(callback)
    
    def _notify_observers(self, obj, old_value, new_value):
        """通知观察者"""
        for observer in self._observers:
            observer(obj, old_value, new_value)

class Person:
    """人（使用可观察属性）"""
    name = ObservableProperty()
    age = ObservableProperty()
    
    def __init__(self, name="", age=0):
        self.name = name
        self.age = age

def on_name_change(person, old_name, new_name):
    print(f"{person} changed name from '{old_name}' to '{new_name}'")

def on_age_change(person, old_age, new_age):
    print(f"{person} changed age from {old_age} to {new_age}")

# 使用示例
person = Person("Alice", 25)
Person.name.observe(on_name_change)
Person.age.observe(on_age_change)

person.name = "Bob"  # 触发观察者
person.age = 30      # 触发观察者
```

### 5. 策略模式如何提高代码灵活性？
答：策略模式定义了一系列算法，把它们一个个封装起来，并且使它们可以互相替换：

```python
# 传统策略模式实现
from abc import ABC, abstractmethod

class SortStrategy(ABC):
    """排序策略接口"""
    @abstractmethod
    def sort(self, data):
        pass

class BubbleSort(SortStrategy):
    """冒泡排序"""
    def sort(self, data):
        arr = data.copy()
        n = len(arr)
        for i in range(n):
            for j in range(0, n-i-1):
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
        return arr

class QuickSort(SortStrategy):
    """快速排序"""
    def sort(self, data):
        arr = data.copy()
        self._quick_sort(arr, 0, len(arr) - 1)
        return arr
    
    def _quick_sort(self, arr, low, high):
        if low < high:
            pi = self._partition(arr, low, high)
            self._quick_sort(arr, low, pi - 1)
            self._quick_sort(arr, pi + 1, high)
    
    def _partition(self, arr, low, high):
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

class MergeSort(SortStrategy):
    """归并排序"""
    def sort(self, data):
        arr = data.copy()
        self._merge_sort(arr)
        return arr
    
    def _merge_sort(self, arr):
        if len(arr) > 1:
            mid = len(arr) // 2
            left = arr[:mid]
            right = arr[mid:]
            
            self._merge_sort(left)
            self._merge_sort(right)
            
            i = j = k = 0
            while i < len(left) and j < len(right):
                if left[i] < right[j]:
                    arr[k] = left[i]
                    i += 1
                else:
                    arr[k] = right[j]
                    j += 1
                k += 1
            
            while i < len(left):
                arr[k] = left[i]
                i += 1
                k += 1
            
            while j < len(right):
                arr[k] = right[j]
                j += 1
                k += 1

class SortContext:
    """排序上下文"""
    def __init__(self, strategy: SortStrategy):
        self._strategy = strategy
    
    def set_strategy(self, strategy: SortStrategy):
        """设置排序策略"""
        self._strategy = strategy
    
    def sort(self, data):
        """执行排序"""
        return self._strategy.sort(data)

# 使用示例
data = [64, 34, 25, 12, 22, 11, 90]
print(f"Original data: {data}")

# 使用冒泡排序
context = SortContext(BubbleSort())
result = context.sort(data)
print(f"Bubble sort: {result}")

# 切换到快速排序
context.set_strategy(QuickSort())
result = context.sort(data)
print(f"Quick sort: {result}")

# 使用函数式策略模式（更Pythonic）
from typing import Callable, List

SortingAlgorithm = Callable[[List[int]], List[int]]

def bubble_sort(data: List[int]) -> List[int]:
    """冒泡排序函数"""
    arr = data.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def quick_sort(data: List[int]) -> List[int]:
    """快速排序函数"""
    if len(data) <= 1:
        return data.copy()
    
    pivot = data[len(data) // 2]
    left = [x for x in data if x < pivot]
    middle = [x for x in data if x == pivot]
    right = [x for x in data if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

def merge_sort(data: List[int]) -> List[int]:
    """归并排序函数"""
    if len(data) <= 1:
        return data.copy()
    
    mid = len(data) // 2
    left = merge_sort(data[:mid])
    right = merge_sort(data[mid:])
    
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result

class FlexibleSorter:
    """灵活排序器"""
    def __init__(self, strategy: SortingAlgorithm = quick_sort):
        self.strategy = strategy
    
    def sort(self, data: List[int]) -> List[int]:
        """执行排序"""
        return self.strategy(data)
    
    def set_strategy(self, strategy: SortingAlgorithm):
        """设置排序策略"""
        self.strategy = strategy

# 使用示例
data = [64, 34, 25, 12, 22, 11, 90]
print(f"Original data: {data}")

sorter = FlexibleSorter(bubble_sort)
print(f"Bubble sort: {sorter.sort(data)}")

sorter.set_strategy(merge_sort)
print(f"Merge sort: {sorter.sort(data)}")

# 使用枚举和字典实现策略选择
from enum import Enum

class SortAlgorithm(Enum):
    BUBBLE = "bubble"
    QUICK = "quick"
    MERGE = "merge"

SORT_STRATEGIES = {
    SortAlgorithm.BUBBLE: bubble_sort,
    SortAlgorithm.QUICK: quick_sort,
    SortAlgorithm.MERGE: merge_sort
}

class ConfigurableSorter:
    """可配置排序器"""
    def __init__(self, algorithm: SortAlgorithm = SortAlgorithm.QUICK):
        self.algorithm = algorithm
    
    def sort(self, data: List[int]) -> List[int]:
        """执行排序"""
        strategy = SORT_STRATEGIES[self.algorithm]
        return strategy(data)
    
    def set_algorithm(self, algorithm: SortAlgorithm):
        """设置算法"""
        self.algorithm = algorithm

# 使用示例
data = [64, 34, 25, 12, 22, 11, 90]

sorter = ConfigurableSorter(SortAlgorithm.BUBBLE)
print(f"Bubble sort: {sorter.sort(data)}")

sorter.set_algorithm(SortAlgorithm.MERGE)
print(f"Merge sort: {sorter.sort(data)}")

# 策略模式的优势：
"""
1. 算法可以自由切换
2. 避免使用多重条件判断语句
3. 扩展性良好，增加新算法容易
4. 符合开闭原则
5. 提高代码可维护性和可测试性
"""
```

## 最佳实践

### 1. 选择合适的设计模式
```python
# 何时使用单例模式
class DatabaseConnectionManager:
    """数据库连接管理器 - 适合单例"""
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.connections = {}
        return cls._instance
    
    def get_connection(self, db_name):
        """获取数据库连接"""
        if db_name not in self.connections:
            # 创建新连接
            self.connections[db_name] = self._create_connection(db_name)
        return self.connections[db_name]
    
    def _create_connection(self, db_name):
        """创建数据库连接"""
        # 实际的连接创建逻辑
        return f"Connection to {db_name}"

# 何时使用工厂模式
class PaymentProcessorFactory:
    """支付处理器工厂 - 适合工厂模式"""
    
    @staticmethod
    def create_processor(payment_type):
        """创建支付处理器"""
        if payment_type == "credit_card":
            return CreditCardProcessor()
        elif payment_type == "paypal":
            return PayPalProcessor()
        elif payment_type == "bitcoin":
            return BitcoinProcessor()
        else:
            raise ValueError(f"Unsupported payment type: {payment_type}")

class PaymentProcessor:
    def process(self, amount):
        raise NotImplementedError

class CreditCardProcessor(PaymentProcessor):
    def process(self, amount):
        return f"Processing ${amount} via Credit Card"

class PayPalProcessor(PaymentProcessor):
    def process(self, amount):
        return f"Processing ${amount} via PayPal"

class BitcoinProcessor(PaymentProcessor):
    def process(self, amount):
        return f"Processing ${amount} via Bitcoin"

# 何时使用观察者模式
class EventManager:
    """事件管理器 - 适合观察者模式"""
    def __init__(self):
        self._listeners = {}
    
    def subscribe(self, event_type, listener):
        """订阅事件"""
        if event_type not in self._listeners:
            self._listeners[event_type] = []
        self._listeners[event_type].append(listener)
    
    def unsubscribe(self, event_type, listener):
        """取消订阅"""
        if event_type in self._listeners:
            self._listeners[event_type].remove(listener)
    
    def notify(self, event_type, data):
        """通知监听者"""
        if event_type in self._listeners:
            for listener in self._listeners[event_type]:
                listener(data)

# 何时使用策略模式
class CompressionStrategy:
    """压缩策略 - 适合策略模式"""
    def compress(self, data):
        raise NotImplementedError

class ZipCompression(CompressionStrategy):
    def compress(self, data):
        return f"ZIP compressed: {data}"

class RarCompression(CompressionStrategy):
    def compress(self, data):
        return f"RAR compressed: {data}"

class SevenZipCompression(CompressionStrategy):
    def compress(self, data):
        return f"7-Zip compressed: {data}"

class FileCompressor:
    """文件压缩器"""
    def __init__(self, strategy: CompressionStrategy):
        self.strategy = strategy
    
    def compress(self, data):
        return self.strategy.compress(data)

# 使用示例
compressor = FileCompressor(ZipCompression())
result = compressor.compress("file data")
print(result)
```

### 2. 避免过度设计
```python
# 不好的做法：过度使用设计模式
class UserManager:
    """过度设计的用户管理器"""
    def __init__(self):
        # 不必要地使用单例
        self._instance = self._get_instance()
        # 不必要地使用工厂
        self.validator = ValidationFactory.create_validator("email")
        # 不必要地使用装饰器
        self.logger = LoggingDecorator(FileLogger())
    
    def _get_instance(self):
        # 单例实现...
        pass

# 好的做法：简单直接
class SimpleUserManager:
    """简单直接的用户管理器"""
    def __init__(self):
        self.users = []
    
    def add_user(self, user):
        if self._is_valid_email(user.email):
            self.users.append(user)
            self._log(f"Added user: {user.name}")
        else:
            raise ValueError("Invalid email")
    
    def _is_valid_email(self, email):
        return "@" in email
    
    def _log(self, message):
        print(f"[LOG] {message}")

# 什么时候不应该使用设计模式
"""
1. 简单问题不需要复杂解决方案
2. 过早优化
3. 团队不熟悉的设计模式
4. 性能敏感的场景
5. 一次性代码
"""

# 重构示例：简化过度设计
# 重构前（复杂）
class ComplexNotificationService:
    def __init__(self):
        self.factory = NotificationFactory()
        self.strategy = DeliveryStrategy()
        self.observer = NotificationObserver()
    
    def send_notification(self, message, recipient):
        notifier = self.factory.create_notifier(recipient.type)
        delivery_plan = self.strategy.plan_delivery(message, recipient)
        result = notifier.notify(delivery_plan)
        self.observer.notify_sent(message, recipient, result)
        return result

# 重构后（简化）
class SimpleNotificationService:
    def send_notification(self, message, recipient):
        """发送通知"""
        if recipient.type == "email":
            return self._send_email(message, recipient)
        elif recipient.type == "sms":
            return self._send_sms(message, recipient)
        else:
            raise ValueError(f"Unsupported recipient type: {recipient.type}")
    
    def _send_email(self, message, recipient):
        # 发送邮件逻辑
        print(f"Sending email to {recipient.address}: {message}")
        return "sent"
    
    def _send_sms(self, message, recipient):
        # 发送短信逻辑
        print(f"Sending SMS to {recipient.phone}: {message}")
        return "sent"
```

### 3. 结合Python特性的设计模式实现
```python
# 使用生成器和迭代器模式
class FibonacciIterator:
    """斐波那契数列迭代器"""
    def __init__(self, max_count):
        self.max_count = max_count
        self.count = 0
        self.a, self.b = 0, 1
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.count >= self.max_count:
            raise StopIteration
        
        result = self.a
        self.a, self.b = self.b, self.a + self.b
        self.count += 1
        return result

# 使用生成器简化实现
def fibonacci_generator(max_count):
    """斐波那契数列生成器"""
    a, b = 0, 1
    count = 0
    while count < max_count:
        yield a
        a, b = b, a + b
        count += 1

# 使用上下文管理器和状态模式
from contextlib import contextmanager

class DatabaseConnection:
    """数据库连接"""
    def __init__(self):
        self.connected = False
        self.transaction_active = False
    
    def connect(self):
        """连接数据库"""
        self.connected = True
        print("Connected to database")
    
    def disconnect(self):
        """断开连接"""
        self.connected = False
        print("Disconnected from database")
    
    def begin_transaction(self):
        """开始事务"""
        if not self.connected:
            raise RuntimeError("Not connected to database")
        self.transaction_active = True
        print("Transaction started")
    
    def commit(self):
        """提交事务"""
        if not self.transaction_active:
            raise RuntimeError("No active transaction")
        self.transaction_active = False
        print("Transaction committed")
    
    def rollback(self):
        """回滚事务"""
        if not self.transaction_active:
            raise RuntimeError("No active transaction")
        self.transaction_active = False
        print("Transaction rolled back")

@contextmanager
def database_transaction(db):
    """数据库事务上下文管理器"""
    try:
        db.begin_transaction()
        yield db
        db.commit()
    except Exception as e:
        db.rollback()
        raise e

# 使用示例
db = DatabaseConnection()
db.connect()

with database_transaction(db):
    # 执行数据库操作
    print("Executing database operations...")
    # 如果发生异常，会自动回滚

# 使用描述符和装饰器模式
class ValidatedAttribute:
    """验证属性描述符"""
    def __init__(self, validator=None):
        self.validator = validator
        self.value = None
    
    def __get__(self, obj, objtype=None):
        return self.value
    
    def __set__(self, obj, value):
        if self.validator and not self.validator(value):
            raise ValueError(f"Invalid value: {value}")
        self.value = value

def email_validator(value):
    """邮箱验证器"""
    return isinstance(value, str) and "@" in value

def age_validator(value):
    """年龄验证器"""
    return isinstance(value, int) and 0 <= value <= 150

class Person:
    """人"""
    email = ValidatedAttribute(email_validator)
    age = ValidatedAttribute(age_validator)
    
    def __init__(self, email, age):
        self.email = email
        self.age = age

# 使用示例
person = Person("test@example.com", 25)
print(f"Email: {person.email}, Age: {person.age}")

# 这会抛出异常
# person.email = "invalid-email"  # ValueError: Invalid value: invalid-email
```

### 4. 测试友好的设计模式
```python
# 依赖注入提高可测试性
from typing import Protocol

class EmailService(Protocol):
    """邮件服务协议"""
    def send_email(self, to: str, subject: str, body: str) -> bool:
        ...

class SMTPEmailService:
    """SMTP邮件服务实现"""
    def send_email(self, to: str, subject: str, body: str) -> bool:
        # 实际的邮件发送逻辑
        print(f"Sending email to {to}: {subject}")
        return True

class MockEmailService:
    """模拟邮件服务（用于测试）"""
    def __init__(self):
        self.sent_emails = []
    
    def send_email(self, to: str, subject: str, body: str) -> bool:
        self.sent_emails.append({
            'to': to,
            'subject': subject,
            'body': body
        })
        return True

class UserService:
    """用户服务"""
    def __init__(self, email_service: EmailService):
        self.email_service = email_service
    
    def register_user(self, email: str, name: str) -> bool:
        """注册用户"""
        # 用户注册逻辑
        success = True  # 假设注册成功
        
        if success:
            # 发送欢迎邮件
            self.email_service.send_email(
                to=email,
                subject="Welcome!",
                body=f"Hello {name}, welcome to our platform!"
            )
        
        return success

# 生产环境使用
real_email_service = SMTPEmailService()
user_service = UserService(real_email_service)

# 测试环境使用
mock_email_service = MockEmailService()
test_user_service = UserService(mock_email_service)

# 测试
def test_user_registration():
    """测试用户注册"""
    result = test_user_service.register_user("test@example.com", "Test User")
    assert result is True
    assert len(mock_email_service.sent_emails) == 1
    assert mock_email_service.sent_emails[0]['to'] == "test@example.com"

# 使用抽象工厂模式提高测试性
class DatabaseFactory(Protocol):
    """数据库工厂协议"""
    def create_user_repository(self):
        ...
    
    def create_order_repository(self):
        ...

class ProductionDatabaseFactory:
    """生产数据库工厂"""
    def create_user_repository(self):
        return ProductionUserRepository()
    
    def create_order_repository(self):
        return ProductionOrderRepository()

class TestDatabaseFactory:
    """测试数据库工厂"""
    def create_user_repository(self):
        return MockUserRepository()
    
    def create_order_repository(self):
        return MockOrderRepository()

class MockUserRepository:
    """模拟用户仓库"""
    def find_by_id(self, user_id):
        return {"id": user_id, "name": "Test User"}

class MockOrderRepository:
    """模拟订单仓库"""
    def find_by_user_id(self, user_id):
        return [{"id": 1, "user_id": user_id, "amount": 100}]

class OrderService:
    """订单服务"""
    def __init__(self, db_factory: DatabaseFactory):
        self.user_repo = db_factory.create_user_repository()
        self.order_repo = db_factory.create_order_repository()
    
    def get_user_orders(self, user_id):
        """获取用户订单"""
        user = self.user_repo.find_by_id(user_id)
        orders = self.order_repo.find_by_user_id(user_id)
        return {"user": user, "orders": orders}

# 生产环境
prod_factory = ProductionDatabaseFactory()
order_service = OrderService(prod_factory)

# 测试环境
test_factory = TestDatabaseFactory()
test_order_service = OrderService(test_factory)

def test_get_user_orders():
    """测试获取用户订单"""
    result = test_order_service.get_user_orders(123)
    assert result["user"]["id"] == 123
    assert len(result["orders"]) == 1
    assert result["orders"][0]["user_id"] == 123
```

## 快速入门提示

1. **学习路径建议**：
   ```python
   # 第一步：掌握基础模式
   # 1. 单例模式 - 理解全局唯一实例的概念
   class SimpleSingleton:
       _instance = None
       
       def __new__(cls):
           if cls._instance is None:
               cls._instance = super().__new__(cls)
           return cls._instance
   
   # 2. 工厂模式 - 理解对象创建的封装
   class AnimalFactory:
       @staticmethod
       def create_animal(animal_type):
           if animal_type == "dog":
               return Dog()
           elif animal_type == "cat":
               return Cat()
   
   # 第二步：学习结构型模式
   # 1. 装饰器模式 - 理解功能增强
   def my_decorator(func):
       def wrapper(*args, **kwargs):
           print("Before function")
           result = func(*args, **kwargs)
           print("After function")
           return result
       return wrapper
   
   # 2. 适配器模式 - 理解接口转换
   class Adapter:
       def __init__(self, adaptee):
           self.adaptee = adaptee
       
       def request(self):
           return self.adaptee.specific_request()
   
   # 第三步：掌握行为型模式
   # 1. 观察者模式 - 理解事件驱动
   class Subject:
       def __init__(self):
           self._observers = []
       
       def attach(self, observer):
           self._observers.append(observer)
       
       def notify(self):
           for observer in self._observers:
               observer.update()
   
   # 2. 策略模式 - 理解算法封装
   class Context:
       def __init__(self, strategy):
           self.strategy = strategy
       
       def execute(self):
           return self.strategy.algorithm()
   ```

2. **实践项目推荐**：
   - 实现一个简单的电商系统，运用多种设计模式
   - 构建一个日志系统，使用观察者模式和策略模式
   - 开发一个游戏框架，使用状态模式和命令模式
   - 创建一个数据处理管道，使用责任链模式

3. **避免的常见错误**：
   ```python
   # 错误1：过度使用设计模式
   # 不好的做法
   class OverEngineeredCalculator:
       def __init__(self):
           self.factory = OperationFactory()
           self.strategy = CalculationStrategy()
           self.observer = CalculationObserver()
   
   # 好的做法
   class SimpleCalculator:
       def add(self, a, b):
           return a + b
       
       def multiply(self, a, b):
           return a * b
   
   # 错误2：忽略Python特性
   # 不好的做法 - 使用传统方式实现单例
   class TraditionalSingleton:
       _instance = None
       
       def __new__(cls):
           if cls._instance is None:
               cls._instance = super().__new__(cls)
           return cls._instance
   
   # 好的做法 - 利用Python模块特性
   # singleton.py
   class _Singleton:
       def __init__(self):
           self.value = 0
   
   instance = _Singleton()
   
   # 使用: from singleton import instance
   
   # 错误3：不考虑测试性
   # 不好的做法
   class BadService:
       def __init__(self):
           self.db = Database()  # 硬编码依赖
   
   # 好的做法
   class GoodService:
       def __init__(self, db):
           self.db = db  # 依赖注入
   ```

4. **推荐学习资源**：
   - 《设计模式：可复用面向对象软件的基础》
   - 《Head First设计模式》
   - Python官方文档中的设计模式示例
   - GitHub上的Python设计模式项目
   - 在线课程和教程

5. **代码质量检查清单**：
   - 是否解决了实际问题而不是虚构问题？
   - 是否增加了不必要的复杂性？
   - 是否易于理解和维护？
   - 是否考虑了测试性？
   - 是否充分利用了Python语言特性？
   - 是否符合SOLID原则？