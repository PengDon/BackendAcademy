# Python反射(Reflection)知识点

## 核心概念速查

### 1. 类型检查与信息获取
- **获取对象类型**：
  ```python
  # 获取对象的类型
  x = 42
  print(type(x))  # <class 'int'>
  
  # 获取类型的名称
  print(type(x).__name__)  # 'int'
  
  # 获取模块名
  print(type(x).__module__)  # 'builtins'
  ```
- **类型判断**：
  ```python
  # 使用isinstance检查对象是否为特定类型的实例
  x = 42
  print(isinstance(x, int))  # True
  print(isinstance(x, (int, float)))  # True，检查是否为多个类型中的一个
  
  # 使用issubclass检查类是否为另一个类的子类
  class A:
      pass
  
  class B(A):
      pass
  
  print(issubclass(B, A))  # True
  print(issubclass(A, B))  # False
  ```
- **获取对象的所有属性和方法**：
  ```python
  # 使用dir获取对象的所有属性和方法名称
  class Person:
      def __init__(self, name, age):
          self.name = name
          self.age = age
      
      def greet(self):
          return f"Hello, my name is {self.name}"
  
  p = Person("Alice", 30)
  print(dir(p))  # 列出所有属性和方法
  # 过滤掉特殊方法，只看普通属性和方法
  print([attr for attr in dir(p) if not attr.startswith('__')])
  ```
- **获取类型的基类**：
  ```python
  # 获取类的所有基类
  print(int.__bases__)  # (<class 'object'>,)
  
  class A:
      pass
  
  class B(A):
      pass
  
  print(B.__bases__)  # (<class '__main__.A'>,)
  ```
- **获取类的MRO(方法解析顺序)**：
  ```python
  # 获取方法解析顺序
  print(int.__mro__)  # (<class 'int'>, <class 'object'>)
  
  class A:
      pass
  
  class B(A):
      pass
  
  class C(B):
      pass
  
  print(C.__mro__)  # (<class '__main__.C'>, <class '__main__.B'>, <class '__main__.A'>, <class 'object'>)
  ```

### 2. 属性访问与操作
- **动态获取属性值**：
  ```python
  # 使用getattr获取对象的属性值
  class Person:
      def __init__(self, name, age):
          self.name = name
          self.age = age
  
  p = Person("Bob", 25)
  
  # 获取存在的属性
  print(getattr(p, 'name'))  # 'Bob'
  
  # 获取不存在的属性（带默认值）
  print(getattr(p, 'gender', 'Unknown'))  # 'Unknown'
  
  # 获取不存在的属性（不带默认值，会抛出AttributeError）
  try:
      print(getattr(p, 'gender'))
  except AttributeError:
      print("属性不存在")
  ```
- **动态设置属性值**：
  ```python
  # 使用setattr设置对象的属性值
  class Person:
      def __init__(self, name):
          self.name = name
  
  p = Person("Charlie")
  
  # 设置现有属性
  setattr(p, 'name', 'David')
  print(p.name)  # 'David'
  
  # 设置新属性
  setattr(p, 'age', 35)
  print(p.age)  # 35
  
  # 设置方法
  def greet(self):
      return f"Hello, I'm {self.name}"
  
  setattr(p, 'greet', greet.__get__(p))  # 绑定方法到实例
  print(p.greet())  # "Hello, I'm David"
  ```
- **检查属性是否存在**：
  ```python
  # 使用hasattr检查对象是否有指定属性
  class Person:
      def __init__(self, name, age):
          self.name = name
          self.age = age
  
  p = Person("Eve", 28)
  
  print(hasattr(p, 'name'))  # True
  print(hasattr(p, 'gender'))  # False
  print(hasattr(p, '__init__'))  # True（特殊方法也会返回True）
  ```
- **删除属性**：
  ```python
  # 使用delattr删除对象的属性
  class Person:
      def __init__(self, name, age):
          self.name = name
          self.age = age
  
  p = Person("Frank", 40)
  
  # 删除属性
  delattr(p, 'age')
  
  # 验证属性已被删除
  try:
      print(p.age)
  except AttributeError:
      print("age属性已被删除")
  ```
- **获取对象的__dict__**：
  ```python
  # 获取对象的属性字典
  class Person:
      def __init__(self, name, age):
          self.name = name
          self.age = age
  
  p = Person("Grace", 33)
  
  # 直接访问__dict__获取所有实例属性
  print(p.__dict__)  # {'name': 'Grace', 'age': 33}
  
  # 可以直接修改__dict__来添加或修改属性
  p.__dict__['gender'] = 'Female'
  print(p.gender)  # 'Female'
  ```

### 3. inspect模块详解
- **获取对象信息**：
  ```python
  import inspect
  
  def example_func(a, b=10, *args, **kwargs):
      """这是一个示例函数"""
      return a + b
  
  class ExampleClass:
      """这是一个示例类"""
      def __init__(self, value):
          self.value = value
      
      def method(self, x):
          """这是一个示例方法"""
          return self.value * x
  
  # 获取函数签名
  sig = inspect.signature(example_func)
  print(sig)  # (a, b=10, *args, **kwargs)
  
  # 获取函数参数信息
  params = sig.parameters
  for name, param in params.items():
      print(f"参数: {name}, 默认值: {param.default if param.default != inspect.Parameter.empty else '无'}")
  
  # 获取源代码
  try:
      print(inspect.getsource(example_func))
      print(inspect.getsource(ExampleClass))
  except OSError:
      print("无法获取源代码（可能在交互环境中）")
  
  # 获取文档字符串
  print(inspect.getdoc(example_func))  # "这是一个示例函数"
  print(inspect.getdoc(ExampleClass))  # "这是一个示例类"
  
  # 获取类的所有成员
  obj = ExampleClass(42)
  members = inspect.getmembers(obj)
  print([name for name, _ in members])
  ```
- **检查对象类型**：
  ```python
  import inspect
  
  def example_func():
      pass
  
  class ExampleClass:
      pass
      
  obj = ExampleClass()
  
  # 检查是否为函数
  print(inspect.isfunction(example_func))  # True
  
  # 检查是否为方法
  print(inspect.ismethod(obj.__init__))  # True (Python 2) 或 False (Python 3)
  # 在Python 3中，实例方法是函数，类方法和静态方法仍然是方法
  
  # 检查是否为类
  print(inspect.isclass(ExampleClass))  # True
  
  # 检查是否为实例
  print(inspect.isinstance(obj, ExampleClass))  # True
  
  # 检查是否为模块
  print(inspect.ismodule(inspect))  # True
  
  # 检查是否为内置函数
  print(inspect.isbuiltin(len))  # True
  ```
- **获取调用栈**：
  ```python
  import inspect
  
  def func1():
      func2()
  
  def func2():
      func3()
  
  def func3():
      # 获取当前调用栈
      stack = inspect.stack()
      print("调用栈:")
      for frame_info in stack:
          print(f"  文件: {frame_info.filename}, 行号: {frame_info.lineno}, 函数: {frame_info.function}")
      
      # 获取当前帧
      frame = inspect.currentframe()
      try:
          # 获取调用者帧
          caller_frame = frame.f_back
          if caller_frame:
              # 获取调用者的局部变量
              caller_locals = caller_frame.f_locals
              print(f"调用者局部变量: {caller_locals}")
      finally:
          # 必须显式删除帧引用以避免内存泄漏
          del frame
  
  func1()
  ```
- **检查参数**：
  ```python
  import inspect
  
  def example_func(a, b=10, *args, **kwargs):
      pass
  
  # 获取参数信息
  sig = inspect.signature(example_func)
  
  # 检查参数类型
  for name, param in sig.parameters.items():
      print(f"参数: {name}")
      print(f"  默认值: {param.default if param.default != inspect.Parameter.empty else '无'}")
      print(f"  类型: {param.kind}")
      # param.kind 可以是:
      # POSITIONAL_OR_KEYWORD - 位置或关键字参数
      # VAR_POSITIONAL - *args 参数
      # KEYWORD_ONLY - 仅限关键字参数（Python 3+）
      # VAR_KEYWORD - **kwargs 参数
      # POSITIONAL_ONLY - 仅限位置参数（Python 3.8+）
  
  # 绑定参数
  bound_args = sig.bind(1, 2, 3, 4, x=5, y=6)
  print(bound_args.args)  # (1, 2, 3, 4)
  print(bound_args.kwargs)  # {'x': 5, 'y': 6}
  ```

### 4. 动态代码执行
- **eval执行表达式**：
  ```python
  # 使用eval执行简单表达式
  x = 10
  y = 20
  result = eval('x + y')
  print(result)  # 30
  
  # 带全局和局部命名空间
  result = eval('x + y', {'x': 5, 'y': 7}, {})
  print(result)  # 12
  
  # 使用编译后的代码对象
  code_obj = compile('x + y', '<string>', 'eval')
  result = eval(code_obj, {'x': 100, 'y': 200})
  print(result)  # 300
  ```
- **exec执行语句块**：
  ```python
  # 使用exec执行语句块
  code = '''
  x = 10
  y = 20
  result = x + y
  print(f"Result: {result}")
  '''
  exec(code)
  
  # 带全局和局部命名空间
  globals_dict = {'__builtins__': __builtins__}
  locals_dict = {}
  exec('z = 30; print(f"Z: {z}")', globals_dict, locals_dict)
  print(locals_dict)  # 包含执行后定义的变量
  
  # 使用编译后的代码对象
  code_obj = compile('''
  a = 5
  b = 10
  c = a * b
  ''', '<string>', 'exec')
  exec(code_obj)
  print(c)  # 50
  ```
- **compile编译代码**：
  ```python
  # compile的三种模式
  
  # 'eval' 模式 - 编译表达式
  expr_code = compile('2 + 3 * 4', '<string>', 'eval')
  print(eval(expr_code))  # 14
  
  # 'exec' 模式 - 编译语句块
  exec_code = compile('''
  def square(x):
      return x * x
  
  result = square(5)
  ''', '<string>', 'exec')
  exec(exec_code)
  print(result)  # 25
  
  # 'single' 模式 - 编译交互式语句（如print语句）
  single_code = compile('print("Hello, World!")', '<string>', 'single')
  exec(single_code)  # 输出: Hello, World!
  ```
- **动态导入模块**：
  ```python
  # 使用__import__动态导入模块
  math_module = __import__('math')
  print(math_module.sqrt(16))  # 4.0
  
  # 导入子模块
  os_path = __import__('os.path', fromlist=['path'])
  print(os_path.join('dir', 'file.txt'))  # 'dir/file.txt'
  
  # 使用importlib动态导入（推荐）
  import importlib
  
  # 导入模块
  sys_module = importlib.import_module('sys')
  print(sys_module.version)  # Python版本信息
  
  # 动态导入并使用函数
  try:
      datetime_module = importlib.import_module('datetime')
      now = datetime_module.datetime.now()
      print(now)
  except ImportError:
      print("模块导入失败")
  ```
- **动态创建类**：
  ```python
  # 使用type动态创建类
  # type(name, bases, dict)
  Person = type('Person', (), {
      'species': 'Human',
      '__init__': lambda self, name, age: setattr(self, '_name', name) or setattr(self, '_age', age),
      'get_name': lambda self: self._name,
      'get_age': lambda self: self._age,
      'set_age': lambda self, age: setattr(self, '_age', age)
  })
  
  # 使用动态创建的类
  p = Person("Alice", 30)
  print(p.get_name())  # 'Alice'
  print(p.get_age())  # 30
  print(p.species)  # 'Human'
  
  # 动态创建带有继承的类
  Employee = type('Employee', (Person,), {
      '__init__': lambda self, name, age, employee_id: Person.__init__(self, name, age) or setattr(self, '_employee_id', employee_id),
      'get_employee_id': lambda self: self._employee_id
  })
  
  e = Employee("Bob", 35, "E12345")
  print(e.get_name())  # 'Bob'
  print(e.get_employee_id())  # 'E12345'
  print(isinstance(e, Person))  # True
  ```

### 5. 元编程与元类
- **元类基础**：
  ```python
  # 元类是创建类的类
  # 自定义简单的元类
  class Meta(type):
      def __new__(mcs, name, bases, attrs):
          # 添加一个类属性
          attrs['created_by_meta'] = True
          
          # 打印创建的类信息
          print(f"创建类: {name}")
          print(f"基类: {bases}")
          print(f"属性: {attrs}")
          
          # 创建并返回类
          return super().__new__(mcs, name, bases, attrs)
  
  # 使用元类
  class MyClass(metaclass=Meta):
      def __init__(self, value):
          self.value = value
      
      def get_value(self):
          return self.value
  
  # 创建实例
  obj = MyClass(42)
  print(obj.created_by_meta)  # True
  print(obj.get_value())  # 42
  ```
- **元类应用示例**：
  ```python
  # 使用元类实现单例模式
  class SingletonMeta(type):
      _instances = {}
      
      def __call__(cls, *args, **kwargs):
          if cls not in cls._instances:
              cls._instances[cls] = super().__call__(*args, **kwargs)
          return cls._instances[cls]
  
  # 使用单例元类
  class SingletonClass(metaclass=SingletonMeta):
      def __init__(self, value):
          self.value = value
  
  # 测试单例
  s1 = SingletonClass(10)
  s2 = SingletonClass(20)  # 不会创建新实例，value不会被修改为20
  print(s1 is s2)  # True
  print(s1.value)  # 10
  print(s2.value)  # 10
  ```
- **元类与类的生命周期**：
  ```python
  class LifecycleMeta(type):
      def __new__(mcs, name, bases, attrs):
          print(f"1. 元类__new__ - 创建类 {name}")
          return super().__new__(mcs, name, bases, attrs)
      
      def __init__(cls, name, bases, attrs):
          print(f"2. 元类__init__ - 初始化类 {name}")
          super().__init__(name, bases, attrs)
      
      def __call__(cls, *args, **kwargs):
          print(f"3. 元类__call__ - 创建 {name} 实例")
          instance = super().__call__(*args, **kwargs)
          print(f"5. 元类__call__ - 实例创建完成")
          return instance
  
  class MyClass(metaclass=LifecycleMeta):
      def __new__(cls, *args, **kwargs):
          print(f"4. 类__new__ - 创建实例")
          return super().__new__(cls)
      
      def __init__(self, value):
          print(f"5. 类__init__ - 初始化实例")
          self.value = value
  
  # 创建实例，观察输出顺序
  obj = MyClass(42)
  ```
- **__slots__属性**：
  ```python
  # 使用__slots__限制类实例可以拥有的属性
  class Person:
      __slots__ = ['name', 'age']  # 只允许这两个属性
      
      def __init__(self, name, age):
          self.name = name
          self.age = age
  
  p = Person("Charlie", 30)
  
  # 可以设置在__slots__中定义的属性
  p.name = "David"
  print(p.name)  # 'David'
  
  # 尝试设置不在__slots__中的属性会引发AttributeError
  try:
      p.gender = "Male"
  except AttributeError as e:
      print(f"错误: {e}")
  
  # 注意：使用__slots__后，实例将没有__dict__属性
  try:
      print(p.__dict__)
  except AttributeError:
      print("没有__dict__属性")
  ```
- **装饰器与元编程**：
  ```python
  # 函数装饰器
  def log_decorator(func):
      def wrapper(*args, **kwargs):
          print(f"调用函数: {func.__name__}")
          result = func(*args, **kwargs)
          print(f"函数 {func.__name__} 调用完成")
          return result
      return wrapper
  
  @log_decorator
  def add(a, b):
      return a + b
  
  # 使用装饰后的函数
  result = add(3, 4)
  print(result)  # 7
  
  # 类装饰器
  class TimingDecorator:
      def __init__(self, func):
          self.func = func
      
      def __call__(self, *args, **kwargs):
          import time
          start_time = time.time()
          result = self.func(*args, **kwargs)
          end_time = time.time()
          print(f"函数 {self.func.__name__} 执行耗时: {end_time - start_time:.6f} 秒")
          return result
  
  @TimingDecorator
  def slow_function():
      import time
      time.sleep(1)
      return "完成"
  
  # 使用类装饰的函数
  result = slow_function()
  ```

### 6. 动态属性管理
- **property装饰器**：
  ```python
  # 使用property装饰器创建属性访问器
  class Circle:
      def __init__(self, radius):
          self._radius = radius  # 私有属性
      
      @property
      def radius(self):
          """获取半径"""
          return self._radius
      
      @radius.setter
      def radius(self, value):
          """设置半径，进行验证"""
          if value <= 0:
              raise ValueError("半径必须为正数")
          self._radius = value
      
      @property
      def area(self):
          """计算面积（只读属性）"""
          import math
          return math.pi * self._radius ** 2
      
      @property
      def circumference(self):
          """计算周长（只读属性）"""
          import math
          return 2 * math.pi * self._radius
  
  # 使用属性
  c = Circle(5)
  print(c.radius)  # 5
  print(c.area)  # 约78.54
  print(c.circumference)  # 约31.42
  
  # 设置属性
  c.radius = 10
  print(c.radius)  # 10
  print(c.area)  # 约314.16
  
  # 尝试设置无效值
  try:
      c.radius = -5
  except ValueError as e:
      print(f"错误: {e}")
  
  # 尝试设置只读属性
  try:
      c.area = 100
  except AttributeError as e:
      print(f"错误: {e}")
  ```
- **描述符协议**：
  ```python
  # 实现描述符协议的类
  class RangeValidator:
      def __init__(self, min_value=None, max_value=None):
          self.min_value = min_value
          self.max_value = max_value
          self.private_name = None
      
      def __set_name__(self, owner, name):
          # 当描述符被分配给类属性时调用
          self.private_name = f"_{name}"
      
      def __get__(self, instance, owner):
          if instance is None:
              return self
          return getattr(instance, self.private_name)
      
      def __set__(self, instance, value):
          # 验证值
          if self.min_value is not None and value < self.min_value:
              raise ValueError(f"值必须大于或等于 {self.min_value}")
          if self.max_value is not None and value > self.max_value:
              raise ValueError(f"值必须小于或等于 {self.max_value}")
          # 设置值
          setattr(instance, self.private_name, value)
  
  # 使用描述符
  class Person:
      age = RangeValidator(min_value=0, max_value=150)
      score = RangeValidator(min_value=0, max_value=100)
      
      def __init__(self, name, age, score):
          self.name = name
          self.age = age
          self.score = score
  
  # 测试描述符
  p = Person("Alice", 30, 95)
  print(p.age)  # 30
  print(p.score)  # 95
  
  # 尝试设置无效值
  try:
      p.age = 200
  except ValueError as e:
      print(f"年龄错误: {e}")
  
  try:
      p.score = -10
  except ValueError as e:
      print(f"分数错误: {e}")
  ```
- **__getattr__, __setattr__, __delattr__**：
  ```python
  # 自定义属性访问行为
  class DynamicAttributes:
      def __init__(self):
          self._attributes = {}
      
      def __getattr__(self, name):
          # 当常规属性查找失败时调用
          print(f"尝试获取属性: {name}")
          if name in self._attributes:
              return self._attributes[name]
          raise AttributeError(f"对象没有属性 '{name}'")
      
      def __setattr__(self, name, value):
          # 设置属性时调用
          if name.startswith('_'):
              # 允许直接设置私有属性
              super().__setattr__(name, value)
          else:
              print(f"设置属性: {name} = {value}")
              self._attributes[name] = value
      
      def __delattr__(self, name):
          # 删除属性时调用
          print(f"删除属性: {name}")
          if name.startswith('_'):
              super().__delattr__(name)
          elif name in self._attributes:
              del self._attributes[name]
          else:
              raise AttributeError(f"对象没有属性 '{name}'")
  
  # 测试动态属性
  obj = DynamicAttributes()
  obj.x = 10  # 设置属性: x = 10
  print(obj.x)  # 尝试获取属性: x
                # 10
  
  obj.y = "hello"  # 设置属性: y = hello
  print(obj.y)  # 尝试获取属性: y
                # hello
  
  del obj.x  # 删除属性: x
  
  try:
      print(obj.x)
  except AttributeError as e:
      print(f"错误: {e}")
  ```

### 7. 反射在实践中的应用
- **配置管理**：
  ```python
  # 使用反射加载配置类
  class Config:
      DEBUG = True
      HOST = 'localhost'
      PORT = 8000
  
  class ProductionConfig(Config):
      DEBUG = False
      HOST = 'example.com'
  
  # 根据环境变量动态选择配置类
  def get_config_class(env='development'):
      config_classes = {
          'development': Config,
          'production': ProductionConfig
      }
      
      config_class = config_classes.get(env.lower())
      if not config_class:
          raise ValueError(f"未知的环境: {env}")
      
      return config_class
  
  # 获取配置实例
  env = 'production'
  ConfigClass = get_config_class(env)
  config = {}
  
  # 使用反射获取所有大写属性作为配置项
  for attr in dir(ConfigClass):
      if attr.isupper() and not attr.startswith('__'):
          config[attr] = getattr(ConfigClass, attr)
  
  print(f"{env} 环境配置:")
  for key, value in config.items():
      print(f"  {key}: {value}")
  ```
- **插件系统**：
  ```python
  # 简单的插件系统实现
  class PluginManager:
      def __init__(self):
          self.plugins = {}
      
      def register(self, name, plugin_class):
          """注册插件"""
          self.plugins[name] = plugin_class
          print(f"插件 '{name}' 已注册")
      
      def load_plugin(self, name, *args, **kwargs):
          """加载并实例化插件"""
          if name not in self.plugins:
              raise ValueError(f"插件 '{name}' 未注册")
          
          plugin_class = self.plugins[name]
          plugin = plugin_class(*args, **kwargs)
          print(f"插件 '{name}' 已加载")
          return plugin
      
      def list_plugins(self):
          """列出所有已注册的插件"""
          return list(self.plugins.keys())
  
  # 定义插件基类
  class Plugin:
      def run(self):
          raise NotImplementedError("插件必须实现run方法")
  
  # 实现具体插件
  class LogPlugin(Plugin):
      def __init__(self, log_file):
          self.log_file = log_file
      
      def run(self):
          print(f"日志插件运行中，日志文件: {self.log_file}")
          return f"记录日志到 {self.log_file}"
  
  class EmailPlugin(Plugin):
      def __init__(self, email):
          self.email = email
      
      def run(self):
          print(f"邮件插件运行中，目标邮箱: {self.email}")
          return f"发送邮件到 {self.email}"
  
  # 使用插件系统
  pm = PluginManager()
  
  # 注册插件
  pm.register('log', LogPlugin)
  pm.register('email', EmailPlugin)
  
  # 列出插件
  print("已注册的插件:", pm.list_plugins())
  
  # 加载并使用插件
  log_plugin = pm.load_plugin('log', 'app.log')
  result1 = log_plugin.run()
  
  email_plugin = pm.load_plugin('email', 'user@example.com')
  result2 = email_plugin.run()
  ```
- **序列化和反序列化**：
  ```python
  # 简单的对象序列化和反序列化
  class Person:
      def __init__(self, name, age, address=None):
          self.name = name
          self.age = age
          self.address = address
      
      def to_dict(self):
          """序列化为字典"""
          return {
              '__class__': self.__class__.__name__,
              '__module__': self.__class__.__module__,
              'name': self.name,
              'age': self.age,
              'address': self.address
          }
      
      @classmethod
      def from_dict(cls, data):
          """从字典反序列化"""
          # 移除类信息，只保留属性数据
          data_copy = data.copy()
          data_copy.pop('__class__', None)
          data_copy.pop('__module__', None)
          return cls(**data_copy)
  
  # 通用的序列化和反序列化函数
  def serialize(obj):
      """将对象序列化为字典"""
      if hasattr(obj, 'to_dict'):
          return obj.to_dict()
      elif isinstance(obj, dict):
          return {key: serialize(value) for key, value in obj.items()}
      elif isinstance(obj, (list, tuple)):
          return [serialize(item) for item in obj]
      else:
          # 基本类型直接返回
          return obj
  
  def deserialize(data):
      """从字典反序列化为对象"""
      if isinstance(data, dict):
          # 检查是否包含类信息
          if '__class__' in data and '__module__' in data:
              # 动态导入模块和类
              module_name = data['__module__']
              class_name = data['__class__']
              
              try:
                  module = importlib.import_module(module_name)
                  cls = getattr(module, class_name)
                  
                  # 如果类有from_dict方法，使用它
                  if hasattr(cls, 'from_dict'):
                      return cls.from_dict(data)
                  else:
                      # 否则直接创建实例
                      data_copy = data.copy()
                      data_copy.pop('__class__', None)
                      data_copy.pop('__module__', None)
                      return cls(**data_copy)
              except (ImportError, AttributeError):
                  print(f"无法导入类: {module_name}.{class_name}")
                  # 回退到普通字典
                  return {key: deserialize(value) for key, value in data.items()}
          else:
              return {key: deserialize(value) for key, value in data.items()}
      elif isinstance(data, (list, tuple)):
          return [deserialize(item) for item in data]
      else:
          return data
  
  # 测试序列化和反序列化
  p = Person("Alice", 30, "123 Main St")
  serialized = serialize(p)
  print("序列化结果:", serialized)
  
  deserialized = deserialize(serialized)
  print("反序列化结果:")
  print(f"  类型: {type(deserialized).__name__}")
  print(f"  名称: {deserialized.name}")
  print(f"  年龄: {deserialized.age}")
  print(f"  地址: {deserialized.address}")
  ```

## 常见面试问题

1. **Python中的反射机制是什么？它有哪些主要用途？**
   - 反射机制是指程序可以访问、检测和修改其自身状态或行为的能力
   - Python的反射主要通过内置函数（如getattr、setattr、hasattr、dir、type、isinstance等）和inspect模块实现
   - 主要用途包括：
     - 动态检查对象的类型和属性
     - 动态访问和修改对象的属性和方法
     - 动态创建类和实例
     - 实现插件系统和配置管理
     - 对象序列化和反序列化
     - 通用框架和库的实现

2. **Python中type()、isinstance()和issubclass()的区别是什么？**
   - `type(obj)`：返回对象obj的实际类型
   - `isinstance(obj, cls)`：检查obj是否是cls类的实例或其子类的实例
   - `issubclass(cls1, cls2)`：检查cls1是否是cls2的子类
   - 区别：
     - type()不会考虑继承关系，只返回对象的实际类型
     - isinstance()会考虑继承关系，更适合检查对象是否属于某种类型
     - issubclass()专门用于检查类之间的继承关系
   - 示例：
     ```python
     class A: pass
     class B(A): pass
     b = B()
     print(type(b) is B)  # True
     print(type(b) is A)  # False
     print(isinstance(b, B))  # True
     print(isinstance(b, A))  # True
     print(issubclass(B, A))  # True
     ```

3. **Python中如何动态获取、设置和检查对象的属性？**
   - 动态获取属性：使用`getattr(obj, name[, default])`
     - 如果属性存在，返回属性值
     - 如果属性不存在且提供了default，返回default
     - 如果属性不存在且没有提供default，抛出AttributeError
   - 动态设置属性：使用`setattr(obj, name, value)`
     - 可以设置现有属性或添加新属性
   - 检查属性是否存在：使用`hasattr(obj, name)`
     - 返回布尔值，表示属性是否存在
   - 这三个函数是Python反射机制的核心，可以在运行时动态操作对象的属性

4. **inspect模块的主要功能是什么？请列举几个常用函数。**
   - inspect模块提供了更高级的内省功能，用于获取对象的详细信息
   - 常用函数包括：
     - `inspect.getmembers(obj)`：获取对象的所有成员（属性和方法）
     - `inspect.getmodule(obj)`：获取定义对象的模块
     - `inspect.getsource(obj)`：获取对象的源代码
     - `inspect.getdoc(obj)`：获取对象的文档字符串
     - `inspect.signature(func)`：获取函数的签名信息
     - `inspect.stack()`：获取当前调用栈
     - `inspect.isfunction(obj)`、`inspect.ismethod(obj)`、`inspect.isclass(obj)`等：检查对象类型
   - inspect模块主要用于调试、动态检查代码结构、创建开发工具等场景

5. **Python中的元类是什么？它有什么作用？**
   - 元类是创建类的类，是类的模板
   - 在Python中，类也是对象，元类负责创建这些类对象
   - 元类的主要作用：
     - 在类创建时自动修改类的属性或行为
     - 实现单例模式、工厂模式等设计模式
     - 强制执行编码规范和约定
     - 实现ORM（对象关系映射）框架
   - 自定义元类需要继承type类，并通常重写`__new__`和`__init__`方法
   - 可以通过`metaclass`参数指定类的元类

6. **Python中`__slots__`的作用是什么？使用它有什么优缺点？**
   - `__slots__`是一个类变量，用于限制类实例可以拥有的属性
   - 优点：
     - 减少内存使用：使用`__slots__`后，实例不会创建`__dict__`字典，节省内存
     - 提高属性访问速度：由于属性查找直接映射，不需要通过字典
     - 防止动态添加属性，增强代码的安全性和可维护性
   - 缺点：
     - 灵活性降低：不能动态添加`__slots__`中未定义的属性
     - 继承问题：子类默认不继承父类的`__slots__`，除非子类也定义了自己的`__slots__`
     - 与`__dict__`不兼容：使用`__slots__`后，实例通常没有`__dict__`属性

7. **Python中如何动态导入模块？有哪些方法？**
   - 使用`__import__`函数：Python的内置函数，较底层
     ```python
     module = __import__('module_name')
     ```
   - 使用`importlib`模块：Python 2.7+推荐的方法，更灵活
     ```python
     import importlib
     module = importlib.import_module('module_name')
     ```
   - 动态导入的主要用途：
     - 插件系统：根据配置或用户输入动态加载功能模块
     - 延迟加载：只在需要时才导入模块，减少启动时间
     - 条件导入：根据不同环境或条件导入不同的模块

8. **Python中的property装饰器有什么作用？如何使用？**
   - property装饰器用于将类的方法转换为属性，提供了一种更优雅的方式来实现getter、setter和deleter
   - 使用方法：
     ```python
     class MyClass:
         def __init__(self, value):
             self._value = value
         
         @property
         def value(self):  # getter
             return self._value
         
         @value.setter
         def value(self, new_value):  # setter
             if new_value < 0:
                 raise ValueError("值不能为负数")
             self._value = new_value
         
         @value.deleter
         def value(self):  # deleter
             del self._value
     ```
   - 优点：
     - 提供了属性访问的统一接口，对用户透明
     - 可以在getter和setter中添加验证和处理逻辑
     - 保持了向后兼容性，即使后来修改为使用getter/setter

9. **Python中的描述符协议是什么？它如何工作？**
   - 描述符协议是Python中实现属性访问控制的一种机制
   - 一个类如果实现了`__get__`、`__set__`或`__delete__`方法中的至少一个，就称为描述符
   - 描述符工作原理：
     - 当访问一个类属性时，如果该属性是描述符实例，则会调用描述符的相应方法
     - `__get__(self, instance, owner)`：获取属性值
     - `__set__(self, instance, value)`：设置属性值
     - `__delete__(self, instance)`：删除属性
   - 描述符常用于实现属性验证、类型检查、惰性加载等功能
   - 标准库中的property、classmethod、staticmethod都是描述符的例子

10. **Python中`__getattr__`、`__setattr__`和`__delattr__`方法的作用是什么？**
    - 这些方法用于自定义对象的属性访问行为
    - `__getattr__(self, name)`：当常规属性查找失败时调用，用于动态处理不存在的属性
    - `__setattr__(self, name, value)`：每次设置属性时调用，包括新属性和现有属性
    - `__delattr__(self, name)`：每次删除属性时调用
    - 使用这些方法可以实现：
      - 动态属性计算
      - 属性访问日志记录
      - 数据验证和转换
      - 虚拟属性系统
    - 注意：在`__setattr__`和`__delattr__`中使用`self.属性名`会导致无限递归，应该使用`super().__setattr__(name, value)`或直接操作`self.__dict__`