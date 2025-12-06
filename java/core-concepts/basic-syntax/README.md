# Java基本语法与变量(Basic Syntax & Variables)知识点

## 核心概念速查

### 1. Java程序结构
- **基本程序结构**：
  ```java
  // 包声明
  package com.example;
  
  // 导入语句
  import java.util.Scanner;
  
  // 类定义
  public class HelloWorld {
      // 主方法 - 程序入口点
      public static void main(String[] args) {
          // 语句
          System.out.println("Hello, World!");
      }
  }
  ```
- **Java源文件结构**：
  - 一个源文件通常包含一个公共类
  - 源文件名必须与公共类名相同（包括大小写）
  - 文件扩展名为`.java`
  - 编译后生成与类名相同的`.class`文件
- **Java关键字**：
  | 类别 | 关键字 |
  |------|--------|
  | 访问修饰符 | `public`, `protected`, `private` |
  | 类/方法修饰符 | `class`, `interface`, `abstract`, `final`, `static`, `synchronized`, `volatile` |
  | 基本类型 | `byte`, `short`, `int`, `long`, `float`, `double`, `char`, `boolean` |
  | 流程控制 | `if`, `else`, `switch`, `case`, `default`, `for`, `while`, `do`, `break`, `continue`, `return` |
  | 异常处理 | `try`, `catch`, `finally`, `throw`, `throws` |
  | 其他 | `package`, `import`, `extends`, `implements`, `instanceof`, `new`, `this`, `super`, `void`, `null`, `true`, `false` |

### 2. 数据类型
- **基本数据类型**：
  | 类型 | 大小 | 范围 | 默认值 | 示例 |
  |------|------|------|--------|------|
  | `byte` | 8位 | -128 到 127 | 0 | `byte b = 100;` |
  | `short` | 16位 | -32,768 到 32,767 | 0 | `short s = 1000;` |
  | `int` | 32位 | -2^31 到 2^31-1 | 0 | `int i = 100000;` |
  | `long` | 64位 | -2^63 到 2^63-1 | 0L | `long l = 100000L;` |
  | `float` | 32位 | IEEE 754 | 0.0f | `float f = 3.14f;` |
  | `double` | 64位 | IEEE 754 | 0.0d | `double d = 3.14;` |
  | `char` | 16位 | 0 到 65,535 | '\u0000' | `char c = 'A';` |
  | `boolean` | 1位 | true/false | false | `boolean b = true;` |
- **引用数据类型**：
  ```java
  // 类类型
  String str = "Hello";  // String是引用类型
  
  // 数组类型
  int[] numbers = {1, 2, 3};  // 数组是引用类型
  
  // 接口类型
  List<String> list = new ArrayList<>();  // List是接口，ArrayList是实现类
  
  // 空引用
  Object obj = null;  // 所有引用类型都可以为null
  ```
- **类型转换**：
  ```java
  // 自动类型转换（小类型到大类型）
  int i = 100;
  long l = i;  // 自动转换为long
  float f = i;  // 自动转换为float
  
  // 强制类型转换（大类型到小类型）
  double d = 10.5;
  int j = (int) d;  // 强制转换为int，结果为10
  
  // 数值到字符串
  String s = String.valueOf(100);
  String s2 = Integer.toString(100);
  
  // 字符串到数值
  int k = Integer.parseInt("100");
  double e = Double.parseDouble("10.5");
  
  // 字符到数值
  char c = '5';
  int num = Character.getNumericValue(c);  // 结果为5
  ```

### 3. 变量与常量
- **变量声明与初始化**：
  ```java
  // 声明变量
  int age;
  String name;
  
  // 声明并初始化
  int age = 25;
  String name = "John";
  boolean isActive = true;
  double salary = 50000.0;
  
  // 一次声明多个变量
  int a, b, c = 10;  // a和b未初始化，c初始化为10
  ```
- **常量声明**：
  ```java
  // 使用final关键字声明常量
  final int MAX_COUNT = 100;
  final double PI = 3.14159;
  final String GREETING = "Hello, World!";
  
  // 类常量（静态常量）
  public static final int MIN_AGE = 18;
  ```
- **变量作用域**：
  ```java
  // 类级变量（成员变量）
  public class ScopeExample {
      int instanceVar;  // 实例变量，每个对象一个副本
      static int classVar;  // 类变量，所有对象共享
      
      // 方法级变量（局部变量）
      public void method() {
          int localVar = 10;  // 局部变量，方法内部可见
          
          // 块级变量
          if (true) {
              int blockVar = 20;  // 块变量，仅在if块内可见
          }
          // blockVar在此处不可访问
      }
  }
  ```
- **变量命名规则**：
  - 必须以字母、下划线(_)、美元符号($)开头
  - 后续字符可以是字母、数字、下划线或美元符号
  - 不能使用Java关键字
  - 区分大小写
  - 建议使用驼峰命名法（除了常量使用全大写加下划线）

### 4. 运算符
- **算术运算符**：
  ```java
  int a = 10, b = 3;
  
  int addition = a + b;      // 13
  int subtraction = a - b;   // 7
  int multiplication = a * b; // 30
  int division = a / b;      // 3 (整数除法)
  int modulus = a % b;       // 1 (余数)
  
  // 自增自减
  int i = 5;
  int j = i++;  // j=5, i=6
  int k = ++i;  // k=7, i=7
  ```
- **关系运算符**：
  ```java
  int a = 10, b = 20;
  
  boolean isEqual = (a == b);     // false
  boolean notEqual = (a != b);    // true
  boolean greater = (a > b);      // false
  boolean less = (a < b);         // true
  boolean greaterOrEqual = (a >= b); // false
  boolean lessOrEqual = (a <= b);    // true
  ```
- **逻辑运算符**：
  ```java
  boolean x = true, y = false;
  
  boolean and = x && y;  // false (短路与)
  boolean or = x || y;   // true (短路或)
  boolean not = !x;      // false (非)
  ```
- **位运算符**：
  ```java
  int a = 60;  // 60 = 0011 1100
  int b = 13;  // 13 = 0000 1101
  
  int andResult = a & b;  // 12 = 0000 1100
  int orResult = a | b;   // 61 = 0011 1101
  int xorResult = a ^ b;  // 49 = 0011 0001
  int notResult = ~a;     // -61 = 1100 0011
  
  int leftShift = a << 2;   // 240 = 1111 0000
  int rightShift = a >> 2;  // 15 = 0000 1111
  int unsignedRightShift = a >>> 2;  // 15 = 0000 1111
  ```
- **赋值运算符**：
  ```java
  int a = 10;  // 简单赋值
  a += 5;      // 相当于 a = a + 5
  a -= 3;      // 相当于 a = a - 3
  a *= 2;      // 相当于 a = a * 2
  a /= 4;      // 相当于 a = a / 4
  a %= 3;      // 相当于 a = a % 3
  
  // 位运算赋值
  a &= 5;      // 相当于 a = a & 5
  a |= 3;      // 相当于 a = a | 3
  a ^= 2;      // 相当于 a = a ^ 2
  a <<= 1;     // 相当于 a = a << 1
  a >>= 1;     // 相当于 a = a >> 1
  ```
- **三元运算符**：
  ```java
  int a = 10, b = 20;
  int max = (a > b) ? a : b;  // 20
  
  String result = (a == b) ? "Equal" : "Not Equal";  // "Not Equal"
  ```

### 5. 控制结构
- **条件语句**：
  ```java
  // if语句
  int age = 18;
  if (age >= 18) {
      System.out.println("Adult");
  }
  
  // if-else语句
  if (age >= 18) {
      System.out.println("Adult");
  } else {
      System.out.println("Minor");
  }
  
  // if-else if-else语句
  int score = 85;
  if (score >= 90) {
      System.out.println("A");
  } else if (score >= 80) {
      System.out.println("B");
  } else if (score >= 70) {
      System.out.println("C");
  } else {
      System.out.println("F");
  }
  
  // 嵌套if语句
  if (age > 0) {
      if (age < 18) {
          System.out.println("Minor");
      } else {
          System.out.println("Adult");
      }
  } else {
      System.out.println("Invalid age");
  }
  ```
- **switch语句**：
  ```java
  int dayOfWeek = 3;
  String dayName;
  
  switch (dayOfWeek) {
      case 1:
          dayName = "Monday";
          break;
      case 2:
          dayName = "Tuesday";
          break;
      case 3:
          dayName = "Wednesday";
          break;
      case 4:
          dayName = "Thursday";
          break;
      case 5:
          dayName = "Friday";
          break;
      case 6:
          dayName = "Saturday";
          break;
      case 7:
          dayName = "Sunday";
          break;
      default:
          dayName = "Invalid day";
          break;
  }
  System.out.println(dayName);
  
  // Java 12+ 的switch表达式（箭头语法）
  dayName = switch (dayOfWeek) {
      case 1 -> "Monday";
      case 2 -> "Tuesday";
      case 3 -> "Wednesday";
      case 4 -> "Thursday";
      case 5 -> "Friday";
      case 6 -> "Saturday";
      case 7 -> "Sunday";
      default -> "Invalid day";
  };
  ```
- **循环语句**：
  ```java
  // for循环
  for (int i = 0; i < 5; i++) {
      System.out.println("Iteration: " + i);
  }
  
  // 增强型for循环（for-each）
  int[] numbers = {1, 2, 3, 4, 5};
  for (int num : numbers) {
      System.out.println(num);
  }
  
  // while循环
  int i = 0;
  while (i < 5) {
      System.out.println("i: " + i);
      i++;
  }
  
  // do-while循环
  int j = 0;
  do {
      System.out.println("j: " + j);
      j++;
  } while (j < 5);
  
  // 嵌套循环
  for (int row = 0; row < 3; row++) {
      for (int col = 0; col < 3; col++) {
          System.out.print("* ");
      }
      System.out.println();
  }
  ```
- **跳转语句**：
  ```java
  // break语句
  for (int i = 0; i < 10; i++) {
      if (i == 5) {
          break;  // 跳出当前循环
      }
      System.out.println(i);
  }
  
  // continue语句
  for (int i = 0; i < 10; i++) {
      if (i % 2 == 0) {
          continue;  // 跳过当前迭代，继续下一次迭代
      }
      System.out.println(i);  // 只输出奇数
  }
  
  // return语句
  public int add(int a, int b) {
      return a + b;  // 返回结果并结束方法
  }
  
  // 带标签的break和continue
  outerLoop:  // 标签
  for (int i = 0; i < 5; i++) {
      for (int j = 0; j < 5; j++) {
          if (i == 2 && j == 2) {
              break outerLoop;  // 跳出外层循环
          }
          if (i == 1 && j == 3) {
              continue outerLoop;  // 跳到外层循环的下一次迭代
          }
      }
  }
  ```

### 6. 数组
- **数组声明与初始化**：
  ```java
  // 声明数组
  int[] numbers;
  String[] names;
  
  // 声明并初始化
  int[] numbers1 = {1, 2, 3, 4, 5};  // 数组字面量
  int[] numbers2 = new int[5];  // 创建长度为5的数组，默认值为0
  int[] numbers3 = new int[]{1, 2, 3, 4, 5};  // 完整语法
  
  // 二维数组
  int[][] matrix = {
      {1, 2, 3},
      {4, 5, 6},
      {7, 8, 9}
  };
  
  int[][] matrix2 = new int[3][3];  // 3x3二维数组
  ```
- **数组操作**：
  ```java
  int[] numbers = {1, 2, 3, 4, 5};
  
  // 访问元素
  int first = numbers[0];  // 1
  int last = numbers[numbers.length - 1];  // 5
  
  // 修改元素
  numbers[0] = 10;  // 数组变为 {10, 2, 3, 4, 5}
  
  // 获取数组长度
  int length = numbers.length;
  
  // 遍历数组
  // 使用for循环
  for (int i = 0; i < numbers.length; i++) {
      System.out.println(numbers[i]);
  }
  
  // 使用增强型for循环
  for (int num : numbers) {
      System.out.println(num);
  }
  
  // 使用数组工具类
  import java.util.Arrays;
  
  // 数组排序
  int[] unsorted = {5, 3, 1, 4, 2};
  Arrays.sort(unsorted);  // 变为 {1, 2, 3, 4, 5}
  
  // 数组复制
  int[] copied = Arrays.copyOf(numbers, numbers.length);
  int[] part = Arrays.copyOfRange(numbers, 1, 3);  // 复制索引1到2的元素
  
  // 数组填充
  int[] filled = new int[5];
  Arrays.fill(filled, 100);  // 所有元素设为100
  
  // 数组比较
  boolean equal = Arrays.equals(numbers, copied);
  
  // 数组转字符串
  String arrayString = Arrays.toString(numbers);  // "[10, 2, 3, 4, 5]"
  ```

### 7. 字符串
- **字符串创建与操作**：
  ```java
  // 创建字符串
  String str1 = "Hello";
  String str2 = new String("Hello");
  char[] chars = {'H', 'e', 'l', 'l', 'o'};
  String str3 = new String(chars);
  
  // 字符串连接
  String greeting = "Hello, " + "World!";
  String name = "John";
  String message = "Hello, " + name + "!";
  
  // StringBuilder（可变字符串）
  StringBuilder sb = new StringBuilder();
  sb.append("Hello");
  sb.append(", ");
  sb.append("World!");
  String result = sb.toString();
  
  // StringBuffer（线程安全的可变字符串）
  StringBuffer buffer = new StringBuffer();
  buffer.append("Hello");
  buffer.append(", ");
  buffer.append("World!");
  String bufferResult = buffer.toString();
  ```
- **字符串方法**：
  ```java
  String str = "Hello, World!";
  
  // 长度
  int length = str.length();  // 13
  
  // 字符访问
  char ch = str.charAt(0);  // 'H'
  
  // 子字符串
  String sub1 = str.substring(0, 5);  // "Hello"
  String sub2 = str.substring(7);  // "World!"
  
  // 查找
  int index = str.indexOf('W');  // 7
  int lastIndex = str.lastIndexOf('o');  // 8
  boolean contains = str.contains("World");  // true
  boolean startsWith = str.startsWith("Hello");  // true
  boolean endsWith = str.endsWith("!");  // true
  
  // 转换
  String lower = str.toLowerCase();  // "hello, world!"
  String upper = str.toUpperCase();  // "HELLO, WORLD!"
  String trimmed = "  Hello  ".trim();  // "Hello"
  
  // 替换
  String replaced = str.replace('o', 'x');  // "Hellx, Wxrld!"
  String replacedAll = str.replaceAll("o", "x");  // "Hellx, Wxrld!"
  String replacedFirst = str.replaceFirst("o", "x");  // "Hellx, World!"
  
  // 分割
  String[] parts = "a,b,c,d".split(",");  // ["a", "b", "c", "d"]
  
  // 比较
  boolean equal = str.equals("Hello, World!");  // true
  boolean equalIgnoreCase = str.equalsIgnoreCase("hello, world!");  // true
  int compare = str.compareTo("Hello");  // 比较字典序
  
  // 空检查
  boolean isEmpty = str.isEmpty();  // false
  boolean isBlank = str.isBlank();  // Java 11+, 检查是否全是空白字符
  
  // 格式化
  String formatted = String.format("Hello, %s!", name);  // "Hello, John!"
  ```

### 8. 类与对象基础
- **类定义**：
  ```java
  // 类定义
  public class Person {
      // 成员变量（属性）
      private String name;
      private int age;
      
      // 构造方法
      public Person() {
          // 无参构造方法
      }
      
      public Person(String name, int age) {
          this.name = name;
          this.age = age;
      }
      
      // 方法（行为）
      public String getName() {
          return name;
      }
      
      public void setName(String name) {
          this.name = name;
      }
      
      public int getAge() {
          return age;
      }
      
      public void setAge(int age) {
          if (age >= 0) {
              this.age = age;
          }
      }
      
      public void greet() {
          System.out.println("Hello, my name is " + name);
      }
  }
  ```
- **对象创建与使用**：
  ```java
  // 创建对象
  Person person1 = new Person();  // 使用无参构造方法
  Person person2 = new Person("Alice", 30);  // 使用有参构造方法
  
  // 设置属性
  person1.setName("Bob");
  person1.setAge(25);
  
  // 获取属性
  String name = person1.getName();  // "Bob"
  int age = person1.getAge();  // 25
  
  // 调用方法
  person1.greet();  // 输出 "Hello, my name is Bob"
  ```
- **this关键字**：
  ```java
  public class ThisExample {
      private int x;
      
      public void setX(int x) {
          this.x = x;  // this.x引用实例变量，x引用参数
      }
      
      public ThisExample getThis() {
          return this;  // 返回当前对象的引用
      }
  }
  ```
- **static关键字**：
  ```java
  public class StaticExample {
      // 静态变量（类变量）
      public static int count = 0;
      
      // 实例变量
      private String name;
      
      // 构造方法
      public StaticExample(String name) {
          this.name = name;
          count++;  // 每次创建对象时增加计数
      }
      
      // 静态方法
      public static int getCount() {
          return count;  // 静态方法可以访问静态变量
          // 不能访问实例变量：return name;  // 错误
      }
      
      // 实例方法
      public String getName() {
          return name;  // 实例方法可以访问实例变量和静态变量
      }
  }
  ```

### 9. 输入与输出
- **控制台输入**：
  ```java
  // 使用Scanner类
  import java.util.Scanner;
  
  public class InputExample {
      public static void main(String[] args) {
          Scanner scanner = new Scanner(System.in);
          
          System.out.print("Enter your name: ");
          String name = scanner.nextLine();  // 读取一行文本
          
          System.out.print("Enter your age: ");
          int age = scanner.nextInt();  // 读取整数
          
          System.out.print("Enter your salary: ");
          double salary = scanner.nextDouble();  // 读取浮点数
          
          System.out.println("Name: " + name);
          System.out.println("Age: " + age);
          System.out.println("Salary: " + salary);
          
          scanner.close();  // 关闭scanner
      }
  }
  ```
- **控制台输出**：
  ```java
  // 基本输出
  System.out.print("Hello");  // 不换行
  System.out.println("World");  // 换行
  
  // 格式化输出
  String name = "Alice";
  int age = 30;
  double salary = 50000.50;
  
  System.out.printf("Name: %s\n", name);
  System.out.printf("Age: %d\n", age);
  System.out.printf("Salary: %.2f\n", salary);
  System.out.printf("Employee: %s, %d years old, salary $%.2f\n", name, age, salary);
  ```
- **文件读写基础**：
  ```java
  // 文件写入（基本）
  import java.io.FileWriter;
  import java.io.IOException;
  
  public class FileWriteExample {
      public static void main(String[] args) {
          try (FileWriter writer = new FileWriter("output.txt")) {
              writer.write("Hello, File!\n");
              writer.write("This is a test.");
          } catch (IOException e) {
              e.printStackTrace();
          }
      }
  }
  
  // 文件读取（基本）
  import java.io.FileReader;
  import java.io.IOException;
  
  public class FileReadExample {
      public static void main(String[] args) {
          try (FileReader reader = new FileReader("output.txt")) {
              int character;
              while ((character = reader.read()) != -1) {
                  System.out.print((char) character);
              }
          } catch (IOException e) {
              e.printStackTrace();
          }
      }
  }
  ```

### 10. 枚举类型
- **枚举定义与使用**：
  ```java
  // 定义枚举
  public enum DayOfWeek {
      MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY, SUNDAY
  }
  
  // 使用枚举
  public class EnumExample {
      public static void main(String[] args) {
          // 枚举变量
          DayOfWeek day = DayOfWeek.MONDAY;
          
          // 比较枚举
          if (day == DayOfWeek.MONDAY) {
              System.out.println("It's Monday");
          }
          
          // 枚举遍历
          for (DayOfWeek d : DayOfWeek.values()) {
              System.out.println(d);
          }
          
          // 枚举名称与值转换
          String name = DayOfWeek.THURSDAY.name();  // "THURSDAY"
          DayOfWeek parsed = DayOfWeek.valueOf("FRIDAY");  // DayOfWeek.FRIDAY
      }
  }
  ```
- **枚举高级特性**：
  ```java
  // 带构造方法和属性的枚举
  public enum Planet {
      MERCURY(3.303e+23, 2.4397e6),
      VENUS(4.869e+24, 6.0518e6),
      EARTH(5.976e+24, 6.37814e6),
      MARS(6.421e+23, 3.3972e6);
      
      private final double mass;   // 质量
      private final double radius; // 半径
      
      // 构造方法
      Planet(double mass, double radius) {
          this.mass = mass;
          this.radius = radius;
      }
      
      // 方法
      public double getMass() {
          return mass;
      }
      
      public double getRadius() {
          return radius;
      }
      
      // 计算表面重力
      public double surfaceGravity() {
          final double G = 6.67300E-11;  // 引力常数
          return G * mass / (radius * radius);
      }
  }
  ```

## 常见面试问题

1. **Java中的基本数据类型有哪些？它们的大小和范围是什么？**
   - **基本数据类型**：byte, short, int, long, float, double, char, boolean
   - **大小**：
     - byte: 8位
     - short: 16位
     - int: 32位
     - long: 64位
     - float: 32位
     - double: 64位
     - char: 16位
     - boolean: 1位（但实际内存占用可能因JVM而异）
   - **范围**：
     - byte: -128到127
     - short: -32,768到32,767
     - int: -2^31到2^31-1
     - long: -2^63到2^63-1
     - float/double: 符合IEEE 754标准
     - char: 0到65,535
     - boolean: true/false

2. **Java中的自动装箱和拆箱是什么？**
   - **自动装箱**：将基本数据类型自动转换为对应的包装类对象
     ```java
     int i = 10;
     Integer wrapper = i;  // 自动装箱
     ```
   - **自动拆箱**：将包装类对象自动转换为对应的基本数据类型
     ```java
     Integer wrapper = 20;
     int j = wrapper;  // 自动拆箱
     ```
   - **注意事项**：
     - 可能会导致性能问题（频繁装箱拆箱）
     - 可能会出现NullPointerException（对null的包装类进行拆箱）
     - Java 5及以上版本支持

3. **String、StringBuilder和StringBuffer的区别是什么？**
   - **String**：
     - 不可变的字符串类
     - 每次修改都会创建新对象，效率低
     - 线程安全
     - 适用于少量修改的场景
   - **StringBuilder**：
     - 可变的字符串类
     - 支持高效修改，不创建新对象
     - 非线程安全
     - 适用于单线程环境下的频繁修改
   - **StringBuffer**：
     - 可变的字符串类
     - 支持高效修改，不创建新对象
     - 线程安全（方法同步）
     - 适用于多线程环境下的频繁修改
     - 性能比StringBuilder略低

4. **Java中的final关键字有什么作用？**
   - **修饰类**：该类不能被继承
     ```java
     public final class FinalClass {}
     ```
   - **修饰方法**：该方法不能被重写
     ```java
     public final void finalMethod() {}
     ```
   - **修饰变量**：该变量必须初始化，之后不能被修改
     ```java
     final int MAX_VALUE = 100;  // 常量
     ```
   - **修饰引用变量**：引用不能改变，但引用的对象内容可以改变
     ```java
     final List<String> list = new ArrayList<>();
     list.add("Hello");  // 合法
     // list = new ArrayList<>();  // 非法，不能改变引用
     ```

5. **Java中的static关键字有什么作用？**
   - **修饰变量**：静态变量（类变量），所有对象共享，属于类
     ```java
     static int count = 0;
     ```
   - **修饰方法**：静态方法，属于类，可以直接通过类名调用，不能访问实例变量
     ```java
     public static void staticMethod() {}
     ```
   - **修饰代码块**：静态代码块，在类加载时执行一次
     ```java
     static {
         // 静态初始化代码
     }
     ```
   - **修饰内部类**：静态内部类，可以不依赖外部类实例而实例化
     ```java
     static class StaticInnerClass {}
     ```

6. **Java中的this和super关键字有什么作用？**
   - **this关键字**：
     - 引用当前对象
     - 区分实例变量和局部变量
     - 调用当前类的构造方法
     - 作为方法返回值返回当前对象
   - **super关键字**：
     - 引用父类对象
     - 调用父类的构造方法
     - 调用父类被重写的方法
     - 访问父类的成员变量

7. **Java中的equals()和==的区别是什么？**
   - **==运算符**：
     - 对于基本数据类型，比较的是值是否相等
     - 对于引用数据类型，比较的是引用（内存地址）是否相等
   - **equals()方法**：
     - 是Object类的方法，默认实现和==相同
     - 许多类（如String、Integer等）重写了equals()方法，用于比较对象的内容是否相等
   - **示例**：
     ```java
     String s1 = "hello";
     String s2 = "hello";
     String s3 = new String("hello");
     
     System.out.println(s1 == s2);  // true（字符串常量池）
     System.out.println(s1 == s3);  // false（不同的内存地址）
     System.out.println(s1.equals(s3));  // true（内容相同）
     ```

8. **Java中的数组和ArrayList有什么区别？**
   - **数组**：
     - 固定大小，创建后不能改变长度
     - 可以存储基本数据类型和对象
     - 直接内存分配
     - 方法较少
     - 性能较高
   - **ArrayList**：
     - 动态大小，自动扩容
     - 只能存储对象（基本类型需要包装类）
     - 基于数组实现
     - 提供丰富的方法（添加、删除、查找等）
     - 性能略低于数组
     - 是Collection框架的一部分

9. **Java中的构造方法有什么特点？**
   - **命名**：与类名相同，无返回类型
   - **作用**：初始化对象，设置初始状态
   - **默认构造方法**：如果没有定义任何构造方法，编译器会自动生成无参构造方法
   - **构造方法重载**：可以定义多个参数列表不同的构造方法
   - **this()和super()**：可以调用当前类或父类的其他构造方法，必须在构造方法的第一行
   - **私有构造方法**：可以防止外部创建对象（单例模式）

10. **Java中的switch语句和if-else if语句有什么区别？**
    - **适用场景**：
      - switch适用于单一变量的多个固定值判断
      - if-else适用于条件复杂的判断
    - **数据类型**：
      - switch支持byte, short, int, char, enum, String（Java 7+）
      - if-else可以处理任何布尔表达式
    - **执行流程**：
      - switch是跳转表，执行效率可能更高（大量分支时）
      - if-else是顺序判断
    - **代码可读性**：
      - 多分支等值判断时switch更清晰
      - 复杂条件时if-else更直观
    - **默认行为**：
      - switch需要显式break，否则会贯穿执行
      - if-else不会贯穿执行

## 最佳实践

1. **变量命名与规范**：
   - 使用有意义的变量名
   - 遵循驼峰命名法（camelCase）
   - 常量使用全大写加下划线（UPPER_SNAKE_CASE）
   - 避免使用单字符变量名（循环变量除外）
   - 类名使用首字母大写的驼峰命名法（PascalCase）

2. **数据类型选择**：
   - 根据实际需求选择最小合适的数据类型（节省内存）
   - 整数计算优先使用int，较大数使用long
   - 浮点数计算优先使用double，精度要求不高时使用float
   - 避免不必要的装箱和拆箱
   - 字符串操作频繁时使用StringBuilder

3. **数组与集合使用**：
   - 固定长度数据使用数组
   - 动态大小数据使用ArrayList等集合
   - 适当指定集合初始容量以减少扩容开销
   - 使用增强型for循环遍历数组和集合
   - 使用Arrays和Collections工具类

4. **代码结构与组织**：
   - 将相关代码组织在一个类中
   - 遵循单一职责原则
   - 使用方法封装重复代码
   - 适当添加注释，但避免过度注释
   - 保持方法简短，一个方法只做一件事

5. **异常处理**：
   - 使用try-with-resources自动关闭资源
   - 捕获具体异常，而不是笼统的Exception
   - 记录异常信息，但不要在生产环境中暴露详细错误
   - 适当使用自定义异常
   - 避免空的catch块

## 快速入门提示

- 掌握基本数据类型及其范围，避免溢出问题
- 理解String的不可变性，在频繁字符串操作时使用StringBuilder
- 熟悉控制流程语句（if-else, switch, for, while）的使用
- 学习使用Scanner类进行控制台输入
- 掌握数组的声明、初始化和基本操作
- 理解类和对象的基本概念，学习创建简单的类和对象
- 学会使用访问修饰符（public, private等）保护数据
- 熟悉Java的命名规范和代码风格
- 使用System.out.println()和System.out.printf()进行输出
- 学习使用javac编译和java运行Java程序