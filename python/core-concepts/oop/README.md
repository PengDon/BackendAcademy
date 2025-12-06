# Python面向对象编程知识点

## 核心概念速查

### 1. 类和对象
- **类定义**：使用`class`关键字定义类
- **对象创建**：类名后跟括号创建实例
- **属性**：对象的数据
- **方法**：对象的行为
- **构造函数**：`__init__`方法，初始化对象
- **快速示例**：
  ```python
  # 类定义
  class Person:
      # 类变量（所有实例共享）
      species = "人类"
      
      # 构造函数
      def __init__(self, name, age):
          # 实例变量（每个实例独有）
          self.name = name
          self.age = age
      
      # 实例方法
      def greet(self):
          return f"你好，我是{self.name}，今年{self.age}岁。"
      
      # 类方法
      @classmethod
      def get_species(cls):
          return cls.species
      
      # 静态方法
      @staticmethod
      def is_adult(age):
          return age >= 18
  
  # 创建对象
  person1 = Person("张三", 25)
  person2 = Person("李四", 30)
  
  # 访问属性
  print(person1.name)  # 输出: 张三
  
  # 调用方法
  print(person1.greet())  # 输出: 你好，我是张三，今年25岁。
  
  # 调用类方法
  print(Person.get_species())  # 输出: 人类
  
  # 调用静态方法
  print(Person.is_adult(20))  # 输出: True
  ```

### 2. 继承
- **概念**：子类继承父类的属性和方法
- **语法**：`class ChildClass(ParentClass)`
- **方法重写**：子类重新定义父类的方法
- **调用父类方法**：使用`super()`函数
- **快速示例**：
  ```python
  # 父类
  class Animal:
      def __init__(self, name):
          self.name = name
      
      def speak(self):
          raise NotImplementedError("子类必须实现这个方法")
  
  # 子类
  class Dog(Animal):
      def speak(self):
          return f"{self.name}说：汪汪！"
  
  # 另一个子类
  class Cat(Animal):
      def speak(self):
          return f"{self.name}说：喵喵！"
  
  # 多重继承
  class Bird(Animal):
      def fly(self):
          return f"{self.name}正在飞翔"
  
  class Parrot(Bird):
      def speak(self):
          return f"{self.name}说：你好！"
  
  # 创建实例
  dog = Dog("小黑")
  cat = Cat("花花")
  parrot = Parrot("波利")
  
  print(dog.speak())    # 输出: 小黑说：汪汪！
  print(cat.speak())    # 输出: 花花说：喵喵！
  print(parrot.speak()) # 输出: 波利说：你好！
  print(parrot.fly())   # 输出: 波利正在飞翔
  ```

### 3. 多态
- **概念**：不同的对象对同一方法有不同的实现
- **动态绑定**：运行时根据对象的实际类型调用相应的方法
- **鸭子类型**："如果它走路像鸭子，叫声像鸭子，那么它就是鸭子"
- **快速示例**：
  ```python
  # 多态示例
  def animal_sound(animal):
      print(animal.speak())
  
  # 使用前面定义的Dog和Cat类
  dog = Dog("小黑")
  cat = Cat("花花")
  
  # 同样的函数，传递不同类型的对象，产生不同的行为
  animal_sound(dog)  # 输出: 小黑说：汪汪！
  animal_sound(cat)  # 输出: 花花说：喵喵！
  
  # 鸭子类型示例
  class Duck:
      def quack(self):
          print("呱呱！")
  
  class Person:
      def quack(self):
          print("我在模仿鸭子叫！呱呱！")
  
  def make_it_quack(duck_like):
      duck_like.quack()
  
  duck = Duck()
  person = Person()
  
  make_it_quack(duck)   # 输出: 呱呱！
  make_it_quack(person) # 输出: 我在模仿鸭子叫！呱呱！
  ```

### 4. 封装
- **概念**：隐藏对象的内部实现细节，只提供公开接口
- **私有属性**：使用双下划线前缀`__`定义
- **属性访问器**：getter和setter方法
- **属性装饰器**：`@property`、`@attr.setter`
- **快速示例**：
  ```python
  class Student:
      def __init__(self, name, age):
          self.name = name        # 公共属性
          self.__age = age        # 私有属性
      
      # 属性装饰器定义getter
      @property
      def age(self):
          return self.__age
      
      # 定义setter
      @age.setter
      def age(self, value):
          if value < 0:
              raise ValueError("年龄不能为负数")
          self.__age = value
      
      # 私有方法
      def __study(self):
          print(f"{self.name}正在学习")
      
      # 公共方法可以调用私有方法
      def do_homework(self):
          self.__study()
          print("完成作业")
  
  # 创建实例
  student = Student("小明", 18)
  
  # 使用属性装饰器
  print(student.age)      # 输出: 18
  student.age = 19        # 设置新值
  # student.age = -1      # 会抛出ValueError
  
  # 不能直接访问私有属性
  # print(student.__age)  # 错误！
  
  # 但可以通过名称修饰访问（不推荐）
  print(student._Student__age)  # 输出: 19
  
  # 调用公共方法
  student.do_homework()
  ```

### 5. 特殊方法（魔术方法）
- **概念**：以双下划线开头和结尾的特殊方法
- **用途**：自定义类的行为，如运算符重载
- **常见特殊方法**：
  - `__init__`：初始化对象
  - `__str__`：返回对象的字符串表示
  - `__repr__`：返回对象的官方字符串表示
  - `__eq__`：定义相等比较
  - 运算符重载方法
- **快速示例**：
  ```python
  class Vector:
      def __init__(self, x, y):
          self.x = x
          self.y = y
      
      # 字符串表示
      def __str__(self):
          return f"Vector({self.x}, {self.y})"
      
      # 官方字符串表示
      def __repr__(self):
          return f"Vector({self.x}, {self.y})"
      
      # 加法运算符重载
      def __add__(self, other):
          return Vector(self.x + other.x, self.y + other.y)
      
      # 相等比较
      def __eq__(self, other):
          return self.x == other.x and self.y == other.y
      
      # 长度计算
      def __len__(self):
          # 这里返回向量的维度，而不是欧几里得长度
          return 2
  
  # 创建实例
  v1 = Vector(1, 2)
  v2 = Vector(3, 4)
  
  # 字符串表示
  print(str(v1))  # 输出: Vector(1, 2)
  
  # 运算符重载
  v3 = v1 + v2    # 调用__add__方法
  print(v3)       # 输出: Vector(4, 6)
  
  # 相等比较
  print(v1 == v2) # 输出: False
  print(v1 == Vector(1, 2)) # 输出: True
  ```

## 常见面试问题

1. **Python中的self参数是什么？**
   - self是实例方法的第一个参数，指向调用该方法的实例
   - 类似于Java中的this关键字
   - 名称self是约定俗成的，不是强制的

2. **Python支持多重继承吗？如何处理菱形继承问题？**
   - 是的，Python支持多重继承
   - 菱形继承问题通过C3算法（方法解析顺序，MRO）解决
   - 可以通过类的`__mro__`属性查看继承顺序

3. **`__init__`和`__new__`方法的区别？**
   - `__new__`是创建实例的方法，返回实例对象
   - `__init__`是初始化实例的方法，不返回值
   - `__new__`在`__init__`之前调用
   - `__new__`通常用于不可变类型的子类化

4. **什么是元类(metaclass)？**
   - 元类是创建类的类
   - 类是元类的实例
   - 默认元类是`type`
   - 用于控制类的创建过程

5. **抽象基类(ABC)是什么？**
   - 抽象基类定义了子类应该实现的接口
   - 使用`abc`模块创建
   - 包含抽象方法，子类必须实现
   - 不能直接实例化

## 最佳实践

1. **遵循单一职责原则**：每个类只负责一个功能
2. **使用有意义的类名和方法名**：提高代码可读性
3. **合理使用继承**：避免过深的继承层次
4. **使用组合而非继承**：当继承关系不明显时
5. **使用属性装饰器**：替代显式的getter和setter方法
6. **避免过度使用私有属性**：Python中的封装主要靠约定
7. **为类和方法添加文档字符串**：说明其功能和用法
8. **使用`isinstance()`进行类型检查**：而非直接检查类型

## 快速入门提示

- 理解类和对象的基本概念
- 掌握继承、多态和封装的实现方式
- 学习使用特殊方法自定义类的行为
- 练习设计简单的类层次结构
- 了解Python特有的面向对象特性
- 学习使用`abc`模块创建抽象基类