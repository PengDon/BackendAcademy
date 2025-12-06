# Java面向对象编程知识点

## 核心概念速查

### 1. 封装 (Encapsulation)
- **概念**：将数据和方法封装在一个单元中，通过访问修饰符控制访问权限
- **访问修饰符**：
  - `private`：仅当前类可见
  - `protected`：当前类、子类、同一包可见
  - `public`：对所有类可见
  - 默认(无修饰符)：同一包可见
- **快速示例**：
  ```java
  public class Person {
      private String name; // 私有属性
      
      // 公共getter方法
      public String getName() {
          return name;
      }
      
      // 公共setter方法
      public void setName(String name) {
          this.name = name;
      }
  }
  ```

### 2. 继承 (Inheritance)
- **概念**：子类继承父类的属性和方法，实现代码复用
- **关键字**：`extends`
- **特点**：Java支持单继承，多重继承可通过接口实现
- **快速示例**：
  ```java
  public class Animal {
      public void eat() {
          System.out.println("Animal eats");
      }
  }
  
  public class Dog extends Animal {
      @Override
      public void eat() {
          System.out.println("Dog eats bones");
      }
  }
  ```

### 3. 多态 (Polymorphism)
- **概念**：同一操作作用于不同的对象，可以有不同的行为
- **实现方式**：方法重载(Overloading)和方法重写(Overriding)
- **快速示例**：
  ```java
  // 方法重写 - 运行时多态
  Animal animal = new Dog(); // 父类引用指向子类对象
  animal.eat(); // 调用子类的eat方法
  
  // 方法重载 - 编译时多态
  public class Calculator {
      public int add(int a, int b) { return a + b; }
      public double add(double a, double b) { return a + b; }
  }
  ```

### 4. 抽象类与接口
- **抽象类**：包含抽象方法的类，使用`abstract`关键字
- **接口**：定义一组抽象方法的规范，Java 8+支持默认方法和静态方法
- **区别**：
  - 抽象类可包含实现代码，接口在Java 8之前只能包含抽象方法
  - 类只能继承一个抽象类，但可以实现多个接口
- **快速示例**：
  ```java
  // 抽象类
  abstract class Shape {
      abstract double calculateArea();
      
      // 普通方法
      void display() {
          System.out.println("Area: " + calculateArea());
      }
  }
  
  // 接口
  interface Drawable {
      void draw();
      
      // 默认方法 (Java 8+)
      default void defaultMethod() {
          System.out.println("Default implementation");
      }
  }
  ```

### 5. 构造方法
- **概念**：创建对象时调用的特殊方法
- **特点**：与类名相同，无返回类型
- **类型**：默认构造方法、有参构造方法、复制构造方法
- **快速示例**：
  ```java
  public class Person {
      private String name;
      private int age;
      
      // 无参构造方法
      public Person() {}
      
      // 有参构造方法
      public Person(String name, int age) {
          this.name = name;
          this.age = age;
      }
      
      // 复制构造方法
      public Person(Person other) {
          this.name = other.name;
          this.age = other.age;
      }
  }
  ```

## 常见面试问题

1. **Java中的多态是如何实现的？**
   - 编译时多态：方法重载
   - 运行时多态：方法重写 + 动态绑定

2. **抽象类和接口的区别？**
   - 抽象类可以有构造方法，接口没有
   - 抽象类可以有实例变量，接口只能有静态常量
   - 类只能继承一个抽象类，但可以实现多个接口

3. **super关键字的作用？**
   - 调用父类的构造方法
   - 调用父类的方法
   - 访问父类的成员变量

4. **this关键字的作用？**
   - 引用当前对象
   - 区分成员变量和局部变量
   - 调用当前类的其他构造方法

## 最佳实践

1. **优先使用组合而非继承**：降低耦合度
2. **封装敏感数据**：使用private修饰符保护属性
3. **遵循单一职责原则**：每个类只负责一个功能
4. **合理使用final关键字**：提高安全性和性能
5. **避免创建过多的继承层次**：保持简洁的类层次结构

## 快速入门提示

- 理解类与对象的关系：类是模板，对象是实例
- 掌握四大特性：封装、继承、多态、抽象
- 熟悉访问修饰符的使用场景
- 练习设计简单的类层次结构
- 学习使用接口实现代码解耦