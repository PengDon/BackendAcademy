# Java快速入门与API速查表

## 快速入门示例

### 基础语法示例

```java
public class BasicJavaExample {
    public static void main(String[] args) {
        // 变量声明与初始化
        int age = 30;
        String name = "Java学习者";
        double salary = 5000.50;
        boolean isEmployed = true;
        
        // 输出到控制台
        System.out.println("Hello, " + name + "!");
        System.out.printf("年龄: %d, 薪资: %.2f, 就业状态: %b\n", age, salary, isEmployed);
        
        // 条件语句
        if (age >= 18) {
            System.out.println("成年人");
        } else {
            System.out.println("未成年人");
        }
        
        // 循环语句
        System.out.println("\n循环示例:");
        for (int i = 1; i <= 5; i++) {
            System.out.println("第 " + i + " 次循环");
        }
        
        // 数组操作
        String[] languages = {"Java", "Python", "Go"};
        System.out.println("\n数组内容:");
        for (String lang : languages) {
            System.out.println("- " + lang);
        }
        
        // 方法调用
        int sum = addNumbers(10, 20);
        System.out.println("\n10 + 20 = " + sum);
        
        // 对象创建和使用
        Person person = new Person("张三", 28);
        System.out.println("\n创建的人物对象: " + person.getName() + ", " + person.getAge() + "岁");
    }
    
    // 方法定义
    public static int addNumbers(int a, int b) {
        return a + b;
    }
    
    // 内部类示例
    static class Person {
        private String name;
        private int age;
        
        // 构造方法
        public Person(String name, int age) {
            this.name = name;
            this.age = age;
        }
        
        // getter方法
        public String getName() {
            return name;
        }
        
        public int getAge() {
            return age;
        }
    }
}
```

### 集合框架快速示例

```java
import java.util.*;
import java.util.stream.Collectors;

public class CollectionsExample {
    public static void main(String[] args) {
        // List示例 - 有序可重复
        System.out.println("=== List示例 ===");
        List<String> fruits = new ArrayList<>();
        fruits.add("苹果");
        fruits.add("香蕉");
        fruits.add("橙子");
        fruits.add("苹果");  // 允许重复
        
        System.out.println("水果列表: " + fruits);
        System.out.println("第二个水果: " + fruits.get(1));
        
        // Set示例 - 无序不可重复
        System.out.println("\n=== Set示例 ===");
        Set<String> uniqueFruits = new HashSet<>(fruits);
        System.out.println("去重后的水果: " + uniqueFruits);
        
        // Map示例 - 键值对
        System.out.println("\n=== Map示例 ===");
        Map<String, Integer> scores = new HashMap<>();
        scores.put("张三", 85);
        scores.put("李四", 92);
        scores.put("王五", 78);
        
        System.out.println("李四的分数: " + scores.get("李四"));
        
        // 遍历Map
        System.out.println("所有成绩:");
        for (Map.Entry<String, Integer> entry : scores.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
        
        // Java 8+ Stream API
        System.out.println("\n=== Stream API示例 ===");
        List<String> longFruits = fruits.stream()
                                       .filter(f -> f.length() > 1)
                                       .collect(Collectors.toList());
        System.out.println("长度大于1的水果: " + longFruits);
        
        // 排序
        List<Integer> sortedScores = scores.values().stream()
                                          .sorted(Comparator.reverseOrder())
                                          .collect(Collectors.toList());
        System.out.println("排序后的成绩: " + sortedScores);
        
        // 聚合操作
        int totalScore = scores.values().stream()
                             .mapToInt(Integer::intValue)
                             .sum();
        System.out.println("总分: " + totalScore);
    }
}
```

### 文件操作快速示例

```java
import java.io.*;
import java.nio.file.*;
import java.util.List;

public class FileOperationsExample {
    public static void main(String[] args) {
        String fileName = "example.txt";
        
        try {
            // 写入文件 (Java 7+ Files类)
            System.out.println("=== 写入文件 ===");
            String content = "这是第一行\n这是第二行\n这是第三行";
            Files.write(Paths.get(fileName), content.getBytes());
            System.out.println("文件写入成功");
            
            // 读取文件 (全部读取)
            System.out.println("\n=== 读取文件(全部) ===");
            String readContent = new String(Files.readAllBytes(Paths.get(fileName)));
            System.out.println("文件内容:\n" + readContent);
            
            // 按行读取
            System.out.println("\n=== 按行读取 ===");
            List<String> lines = Files.readAllLines(Paths.get(fileName));
            System.out.println("文件行数: " + lines.size());
            for (int i = 0; i < lines.size(); i++) {
                System.out.println("第" + (i+1) + "行: " + lines.get(i));
            }
            
            // 追加内容
            System.out.println("\n=== 追加内容 ===");
            String additionalContent = "\n这是追加的内容";
            Files.write(Paths.get(fileName), additionalContent.getBytes(), StandardOpenOption.APPEND);
            System.out.println("内容追加成功");
            
            // 使用BufferedReader读取 (大文件推荐)
            System.out.println("\n=== 使用BufferedReader读取 ===");
            try (BufferedReader reader = Files.newBufferedReader(Paths.get(fileName))) {
                String line;
                while ((line = reader.readLine()) != null) {
                    System.out.println("读取: " + line);
                }
            }
            
            // 使用BufferedWriter写入 (大文件推荐)
            System.out.println("\n=== 使用BufferedWriter写入 ===");
            try (BufferedWriter writer = Files.newBufferedWriter(Paths.get("output.txt"))) {
                writer.write("这是使用BufferedWriter写入的内容\n");
                writer.write("第二行内容");
            }
            System.out.println("BufferedWriter写入成功");
            
            // 复制文件
            System.out.println("\n=== 复制文件 ===");
            Files.copy(Paths.get(fileName), Paths.get("copy_example.txt"), StandardCopyOption.REPLACE_EXISTING);
            System.out.println("文件复制成功");
            
            // 删除文件
            System.out.println("\n=== 删除文件 ===");
            Files.deleteIfExists(Paths.get("copy_example.txt"));
            Files.deleteIfExists(Paths.get("output.txt"));
            System.out.println("临时文件删除成功");
            
        } catch (IOException e) {
            System.err.println("文件操作出错: " + e.getMessage());
            e.printStackTrace();
        }
    }
}
```

## 关键API速查表

### 1. 基础数据类型与包装类

| 基本类型 | 包装类 | 大小 | 默认值 | 常用方法 |
|---------|-------|------|-------|----------|
| byte | Byte | 8位 | 0 | valueOf(), parseByte(), byteValue() |
| short | Short | 16位 | 0 | valueOf(), parseShort(), shortValue() |
| int | Integer | 32位 | 0 | valueOf(), parseInt(), intValue(), toString() |
| long | Long | 64位 | 0L | valueOf(), parseLong(), longValue() |
| float | Float | 32位 | 0.0f | valueOf(), parseFloat(), floatValue() |
| double | Double | 64位 | 0.0d | valueOf(), parseDouble(), doubleValue() |
| boolean | Boolean | 1位 | false | valueOf(), parseBoolean(), booleanValue() |
| char | Character | 16位 | '\u0000' | isLetter(), isDigit(), isWhitespace(), toUpperCase() |

### 2. String类常用方法

| 方法签名 | 描述 | 示例 |
|---------|------|------|
| `length()` | 获取字符串长度 | `"hello".length()` → 5 |
| `charAt(int index)` | 获取指定位置字符 | `"hello".charAt(1)` → 'e' |
| `substring(int beginIndex)` | 从指定位置截取子串 | `"hello".substring(2)` → "llo" |
| `substring(int beginIndex, int endIndex)` | 截取指定范围子串 | `"hello".substring(1, 4)` → "ell" |
| `equals(Object obj)` | 比较字符串内容 | `"hello".equals("world")` → false |
| `equalsIgnoreCase(String anotherString)` | 忽略大小写比较 | `"Hello".equalsIgnoreCase("hello")` → true |
| `startsWith(String prefix)` | 是否以指定前缀开始 | `"hello".startsWith("he")` → true |
| `endsWith(String suffix)` | 是否以指定后缀结束 | `"hello".endsWith("lo")` → true |
| `contains(CharSequence s)` | 是否包含指定子串 | `"hello".contains("ell")` → true |
| `indexOf(String str)` | 查找子串首次出现位置 | `"hello".indexOf("l")` → 2 |
| `lastIndexOf(String str)` | 查找子串最后出现位置 | `"hello".lastIndexOf("l")` → 3 |
| `replace(char oldChar, char newChar)` | 替换字符 | `"hello".replace('l', 'x')` → "hexxo" |
| `replace(CharSequence target, CharSequence replacement)` | 替换子串 | `"hello".replace("ll", "xx")` → "hexxo" |
| `split(String regex)` | 按正则分割字符串 | `"a,b,c".split(",")` → ["a","b","c"] |
| `trim()` | 去除首尾空白 | `"  hello  ".trim()` → "hello" |
| `toLowerCase()` | 转小写 | `"Hello".toLowerCase()` → "hello" |
| `toUpperCase()` | 转大写 | `"Hello".toUpperCase()` → "HELLO" |
| `isEmpty()` | 是否为空字符串 | `"hello".isEmpty()` → false |
| `join(CharSequence delimiter, CharSequence... elements)` | 连接多个字符串 | `String.join(",", "a", "b", "c")` → "a,b,c" |

### 3. 集合框架核心接口和实现类

#### List接口

| 方法签名 | 描述 | 常用实现类 |
|---------|------|----------|
| `add(E e)` | 添加元素 | ArrayList, LinkedList, Vector |
| `get(int index)` | 获取指定位置元素 | ArrayList, LinkedList, Vector |
| `set(int index, E element)` | 设置指定位置元素 | ArrayList, LinkedList, Vector |
| `remove(int index)` | 删除指定位置元素 | ArrayList, LinkedList, Vector |
| `size()` | 获取列表大小 | ArrayList, LinkedList, Vector |
| `indexOf(Object o)` | 查找元素首次出现位置 | ArrayList, LinkedList, Vector |
| `contains(Object o)` | 判断是否包含指定元素 | ArrayList, LinkedList, Vector |
| `clear()` | 清空列表 | ArrayList, LinkedList, Vector |

#### Set接口

| 方法签名 | 描述 | 常用实现类 |
|---------|------|----------|
| `add(E e)` | 添加元素 | HashSet, LinkedHashSet, TreeSet |
| `remove(Object o)` | 删除元素 | HashSet, LinkedHashSet, TreeSet |
| `contains(Object o)` | 判断是否包含指定元素 | HashSet, LinkedHashSet, TreeSet |
| `size()` | 获取集合大小 | HashSet, LinkedHashSet, TreeSet |
| `clear()` | 清空集合 | HashSet, LinkedHashSet, TreeSet |

#### Map接口

| 方法签名 | 描述 | 常用实现类 |
|---------|------|----------|
| `put(K key, V value)` | 添加键值对 | HashMap, LinkedHashMap, TreeMap, Hashtable |
| `get(Object key)` | 根据键获取值 | HashMap, LinkedHashMap, TreeMap, Hashtable |
| `remove(Object key)` | 根据键删除键值对 | HashMap, LinkedHashMap, TreeMap, Hashtable |
| `containsKey(Object key)` | 判断是否包含指定键 | HashMap, LinkedHashMap, TreeMap, Hashtable |
| `containsValue(Object value)` | 判断是否包含指定值 | HashMap, LinkedHashMap, TreeMap, Hashtable |
| `size()` | 获取键值对数量 | HashMap, LinkedHashMap, TreeMap, Hashtable |
| `clear()` | 清空Map | HashMap, LinkedHashMap, TreeMap, Hashtable |
| `keySet()` | 获取所有键的集合 | HashMap, LinkedHashMap, TreeMap, Hashtable |
| `values()` | 获取所有值的集合 | HashMap, LinkedHashMap, TreeMap, Hashtable |
| `entrySet()` | 获取所有键值对的集合 | HashMap, LinkedHashMap, TreeMap, Hashtable |

### 4. Stream API常用操作

| 操作类型 | 方法 | 描述 |
|---------|------|------|
| **创建流** | `stream()` | 从集合创建顺序流 |
| | `parallelStream()` | 创建并行流 |
| | `Stream.of(T... values)` | 从值创建流 |
| | `Arrays.stream(T[] array)` | 从数组创建流 |
| **中间操作** | `filter(Predicate<T> predicate)` | 过滤元素 |
| | `map(Function<T, R> mapper)` | 元素映射转换 |
| | `flatMap(Function<T, Stream<R>> mapper)` | 扁平化映射 |
| | `distinct()` | 去重 |
| | `sorted()` | 自然排序 |
| | `sorted(Comparator<T> comparator)` | 自定义排序 |
| | `limit(long maxSize)` | 限制元素数量 |
| | `skip(long n)` | 跳过前n个元素 |
| | `peek(Consumer<T> action)` | 遍历元素并执行操作 |
| **终端操作** | `forEach(Consumer<T> action)` | 遍历元素 |
| | `toArray()` | 转换为数组 |
| | `collect(Collector<T, A, R> collector)` | 收集到集合 |
| | `count()` | 计数 |
| | `min(Comparator<T> comparator)` | 最小值 |
| | `max(Comparator<T> comparator)` | 最大值 |
| | `findFirst()` | 查找第一个元素 |
| | `findAny()` | 查找任意元素 |
| | `anyMatch(Predicate<T> predicate)` | 是否有任一元素匹配 |
| | `allMatch(Predicate<T> predicate)` | 是否所有元素都匹配 |
| | `noneMatch(Predicate<T> predicate)` | 是否没有元素匹配 |
| | `reduce(T identity, BinaryOperator<T> accumulator)` | 归约操作 |

### 5. 异常处理

| 异常类型 | 描述 | 处理方式 |
|---------|------|----------|
| `Exception` | 可检查异常基类 | try-catch-finally |
| `RuntimeException` | 运行时异常基类 | 不需要显式捕获 |
| `IOException` | IO操作异常 | try-catch或throws |
| `ClassNotFoundException` | 类未找到异常 | try-catch或throws |
| `NullPointerException` | 空指针异常 | 检查对象是否为null |
| `IndexOutOfBoundsException` | 索引越界异常 | 检查索引范围 |
| `ArithmeticException` | 算术异常 | 避免除以零等操作 |
| `NumberFormatException` | 数字格式异常 | 检查字符串格式 |

### 6. 多线程编程

| 类/接口 | 主要方法 | 描述 |
|---------|---------|------|
| `Thread` | `start()`, `run()`, `sleep()`, `join()`, `interrupt()` | 线程类，控制线程生命周期 |
| `Runnable` | `run()` | 线程任务接口 |
| `Callable<T>` | `call()` | 带返回值的线程任务 |
| `Future<T>` | `get()`, `cancel()`, `isDone()` | 异步计算结果 |
| `ExecutorService` | `execute()`, `submit()`, `shutdown()` | 线程池接口 |
| `Executors` | 静态工厂方法 | 创建各类线程池 |
| `synchronized` | 关键字 | 同步方法或代码块 |
| `ReentrantLock` | `lock()`, `unlock()`, `tryLock()` | 可重入锁 |
| `CountDownLatch` | `countDown()`, `await()` | 线程同步工具 |
| `CyclicBarrier` | `await()` | 线程同步工具 |
| `Semaphore` | `acquire()`, `release()` | 信号量 |

### 7. 日期时间API (Java 8+)

| 类 | 主要方法 | 描述 |
|-----|---------|------|
| `LocalDate` | `now()`, `of()`, `plusDays()`, `minusDays()`, `isBefore()` | 表示日期(年-月-日) |
| `LocalTime` | `now()`, `of()`, `plusHours()`, `minusMinutes()` | 表示时间(时-分-秒) |
| `LocalDateTime` | `now()`, `of()`, `plus()`, `minus()`, `format()` | 表示日期和时间 |
| `ZonedDateTime` | `now()`, `of()`, `withZoneSameInstant()` | 带时区的日期时间 |
| `DateTimeFormatter` | `ofPattern()`, `format()`, `parse()` | 格式化和解析日期时间 |
| `Duration` | `between()`, `ofDays()`, `ofHours()` | 表示时间间隔 |
| `Period` | `between()`, `ofDays()`, `ofMonths()` | 表示日期间隔 |

## 常见代码模板

### 1. 主类与主方法

```java
public class Main {
    public static void main(String[] args) {
        // 程序入口
        System.out.println("Hello World!");
    }
}
```

### 2. 带资源的try-with-resources (Java 7+)

```java
// 自动关闭资源
try (FileInputStream fis = new FileInputStream("file.txt");
     FileOutputStream fos = new FileOutputStream("output.txt");
     BufferedReader reader = new BufferedReader(new InputStreamReader(fis))) {
    // 操作资源
    String line;
    while ((line = reader.readLine()) != null) {
        // 处理每行数据
    }
} catch (IOException e) {
    // 异常处理
    e.printStackTrace();
}
```

### 3. 线程池创建与使用

```java
// 创建线程池
ExecutorService executor = Executors.newFixedThreadPool(5);

// 提交任务
for (int i = 0; i < 10; i++) {
    final int taskId = i;
    executor.submit(() -> {
        System.out.println("执行任务 " + taskId + ", 线程: " + Thread.currentThread().getName());
        try {
            Thread.sleep(1000); // 模拟工作
        } catch (InterruptedException e) {
            e.printStackTrace();
        }
    });
}

// 关闭线程池
// executor.shutdown(); // 等待任务完成后关闭
// executor.shutdownNow(); // 立即关闭，尝试中断正在执行的任务

// 等待线程池终止
try {
    if (!executor.awaitTermination(60, TimeUnit.SECONDS)) {
        executor.shutdownNow();
    }
} catch (InterruptedException e) {
    executor.shutdownNow();
}
```

### 4. 单例模式 (线程安全的双重检查锁定)

```java
public class Singleton {
    // volatile防止指令重排
    private static volatile Singleton instance;
    
    // 私有构造方法
    private Singleton() {
        // 防止通过反射创建实例
        if (instance != null) {
            throw new RuntimeException("请使用getInstance()方法获取实例");
        }
    }
    
    // 公共获取实例的方法
    public static Singleton getInstance() {
        // 第一次检查
        if (instance == null) {
            // 同步锁
            synchronized (Singleton.class) {
                // 第二次检查
                if (instance == null) {
                    instance = new Singleton();
                }
            }
        }
        return instance;
    }
}
```

### 5. 日期时间格式化与解析

```java
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

// 格式化日期时间
LocalDateTime now = LocalDateTime.now();
DateTimeFormatter formatter = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss");
String formattedDateTime = now.format(formatter);
System.out.println("格式化后的日期时间: " + formattedDateTime);

// 解析字符串为日期时间
String dateTimeStr = "2023-05-15 14:30:45";
LocalDateTime parsedDateTime = LocalDateTime.parse(dateTimeStr, formatter);
System.out.println("解析后的日期时间: " + parsedDateTime);
```

## 开发建议

1. **代码风格**：
   - 使用有意义的变量名和方法名
   - 遵循Java命名规范（驼峰命名法）
   - 保持适当的缩进和空行
   - 添加必要的注释

2. **异常处理**：
   - 捕获具体异常而非通用Exception
   - 提供有意义的错误信息
   - 避免空的catch块
   - 使用try-with-resources管理资源

3. **性能优化**：
   - 使用StringBuilder拼接字符串
   - 合理选择集合类（ArrayList vs LinkedList）
   - 避免不必要的对象创建
   - 使用懒加载和缓存

4. **并发编程**：
   - 避免使用共享可变状态
   - 使用线程安全的集合类
   - 正确使用锁和同步机制
   - 使用线程池而非直接创建线程

5. **最佳实践**：
   - 遵循单一职责原则
   - 编写单元测试
   - 使用日志框架而非System.out.println
   - 定期代码审查和重构