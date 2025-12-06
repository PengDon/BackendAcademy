# Java 函数式编程 (Functional Programming)

## 1. 基本概念

**函数式编程（Functional Programming）**是一种编程范式，它将计算视为数学函数的求值，避免状态变化和可变数据。Java从Java 8开始引入了函数式编程的特性，主要包括Lambda表达式、函数式接口、方法引用、Stream API等。

### 1.1 函数式编程的核心原则

- **不可变性（Immutability）**：数据一旦创建就不能修改
- **函数是一等公民**：函数可以作为参数传递，也可以作为返回值
- **声明式编程**：描述"做什么"而不是"怎么做"
- **无副作用**：函数的执行不依赖于外部状态，也不改变外部状态
- **高阶函数**：可以接受其他函数作为参数或返回函数的函数

### 1.2 为什么Java需要函数式编程

- **更简洁的代码**：减少样板代码，提高可读性
- **更好的并行处理**：更容易利用多核处理器进行并行计算
- **更易于测试**：无状态函数更容易测试和推理
- **更优雅的数据处理**：特别适合集合操作和数据流处理

## 2. Lambda表达式

### 2.1 什么是Lambda表达式

Lambda表达式是一个匿名函数，它允许将函数作为参数传递给其他方法，或者将函数作为返回值。

### 2.2 Lambda表达式的语法

``java
(parameters) -> expression
```

或者

``java
(parameters) -> {
    statements;
    return result;
}
```

### 2.3 Lambda表达式的基本示例

``java
// 无参数，返回一个值
() -> 42

// 一个参数，返回其值
x -> x

// 两个参数，返回它们的和
(x, y) -> x + y

// 带类型声明的参数
(String s) -> s.length()

// 多语句的Lambda体
(x, y) -> {
    int sum = x + y;
    return sum * 2;
}
```

### 2.4 Lambda表达式的使用场景

``java
// 作为Runnable参数
new Thread(() -> System.out.println("Hello from Lambda!"))
    .start();

// 作为Comparator参数
List<String> names = Arrays.asList("Alice", "Bob", "Charlie");
names.sort((a, b) -> a.compareTo(b));

// 作为Predicate参数
List<Integer> numbers = Arrays.asList(1, 2, 3, 4, 5);
numbers.removeIf(n -> n % 2 == 0); // 移除偶数

// 作为Function参数
List<String> words = Arrays.asList("Hello", "Lambda", "Java");
List<Integer> lengths = words.stream()
    .map(s -> s.length())
    .collect(Collectors.toList());
```

## 3. 函数式接口

### 3.1 什么是函数式接口

**函数式接口（Functional Interface）**是只包含一个抽象方法的接口。Java 8引入了`@FunctionalInterface`注解来标记这种接口。

### 3.2 Java内置的函数式接口

Java 8在`java.util.function`包中提供了一系列内置的函数式接口：

| 接口名称 | 方法签名 | 描述 |
|---------|---------|------|
| `Predicate<T>` | `boolean test(T t)` | 接受一个参数，返回布尔值 |
| `Consumer<T>` | `void accept(T t)` | 接受一个参数，无返回值 |
| `Function<T, R>` | `R apply(T t)` | 接受一个参数，返回一个结果 |
| `Supplier<T>` | `T get()` | 无参数，返回一个结果 |
| `UnaryOperator<T>` | `T apply(T t)` | 接受一个T类型参数，返回T类型结果 |
| `BinaryOperator<T>` | `T apply(T t1, T t2)` | 接受两个T类型参数，返回T类型结果 |
| `BiPredicate<T, U>` | `boolean test(T t, U u)` | 接受两个参数，返回布尔值 |
| `BiConsumer<T, U>` | `void accept(T t, U u)` | 接受两个参数，无返回值 |
| `BiFunction<T, U, R>` | `R apply(T t, U u)` | 接受两个参数，返回一个结果 |

### 3.3 使用函数式接口的示例

``java
// Predicate示例：检查字符串是否为空
Predicate<String> isEmpty = s -> s == null || s.isEmpty();
System.out.println(isEmpty.test("")); // true
System.out.println(isEmpty.test("Hello")); // false

// Consumer示例：打印元素
Consumer<String> printer = s -> System.out.println(s);
printer.accept("Hello, Java!");

// Function示例：计算字符串长度
Function<String, Integer> lengthFunction = s -> s.length();
Integer length = lengthFunction.apply("Hello"); // 5

// Supplier示例：生成随机数
Supplier<Double> randomSupplier = () -> Math.random();
Double random = randomSupplier.get();

// UnaryOperator示例：字符串转大写
UnaryOperator<String> toUpperCase = s -> s.toUpperCase();
String upper = toUpperCase.apply("hello"); // "HELLO"

// BinaryOperator示例：整数加法
BinaryOperator<Integer> add = (a, b) -> a + b;
Integer sum = add.apply(5, 3); // 8
```

### 3.4 创建自定义函数式接口

``java
// 使用@FunctionalInterface注解
@FunctionalInterface
interface Calculator {
    int calculate(int a, int b);
    
    // 允许有默认方法
    default int add(int a, int b) {
        return a + b;
    }
    
    // 允许有静态方法
    static int multiply(int a, int b) {
        return a * b;
    }
}

// 使用自定义函数式接口
Calculator add = (a, b) -> a + b;
Calculator subtract = (a, b) -> a - b;
Calculator multiply = (a, b) -> a * b;

System.out.println(add.calculate(10, 5)); // 15
System.out.println(subtract.calculate(10, 5)); // 5
System.out.println(multiply.calculate(10, 5)); // 50
```

## 4. 方法引用

### 4.1 什么是方法引用

方法引用（Method Reference）是Lambda表达式的一种简化形式，它直接引用已存在的方法。

### 4.2 方法引用的类型

1. **静态方法引用**：`ClassName::staticMethodName`
2. **实例方法引用**：`instance::instanceMethodName`
3. **对象方法引用**：`ClassName::instanceMethodName`（第一个参数作为调用者）
4. **构造方法引用**：`ClassName::new`

### 4.3 方法引用的示例

``java
// 1. 静态方法引用
Function<String, Integer> parseInt = Integer::parseInt;
Integer number = parseInt.apply("123"); // 123

// 2. 实例方法引用
String str = "Hello, Java!";
Supplier<Integer> lengthSupplier = str::length;
Integer len = lengthSupplier.get(); // 12

// 3. 对象方法引用（第一个参数作为调用者）
BiPredicate<String, String> startsWith = String::startsWith;
boolean result = startsWith.test("Hello", "He"); // true

// 4. 构造方法引用
Supplier<List<String>> listSupplier = ArrayList<String>::new;
List<String> list = listSupplier.get();

Function<Integer, String[]> arrayCreator = String[]::new;
String[] array = arrayCreator.apply(5); // 创建长度为5的String数组

// 在集合操作中使用方法引用
List<String> names = Arrays.asList("Alice", "Bob", "Charlie");

// 静态方法引用
names.forEach(System.out::println);

// 对象方法引用
names.sort(String::compareToIgnoreCase);

// 实例方法引用
Consumer<String> logger = Logger.getLogger("Demo")::info;
names.forEach(logger);
```

## 5. Stream API

### 5.1 什么是Stream

Stream是Java 8引入的一种处理集合的新方式，它允许以声明式方式处理数据集合。Stream不是数据结构，而是一种从数据源获取元素并对其进行处理的管道。

### 5.2 Stream的特点

- **不存储数据**：Stream不存储数据，只是提供操作数据的方法
- **不修改源数据**：Stream操作不会修改原始数据结构，而是返回新的Stream
- **延迟执行**：中间操作是延迟执行的，只有在执行终止操作时才会执行
- **可并行**：Stream可以轻松实现并行处理

### 5.3 创建Stream的方式

``java
// 1. 从集合创建
List<String> list = Arrays.asList("a", "b", "c");
Stream<String> streamFromList = list.stream();

// 2. 从数组创建
String[] array = {"a", "b", "c"};
Stream<String> streamFromArray = Arrays.stream(array);

// 3. 使用Stream.of()
Stream<String> streamOf = Stream.of("a", "b", "c");

// 4. 创建空Stream
Stream<String> emptyStream = Stream.empty();

// 5. 使用Stream.iterate()创建无限流
Stream<Integer> infiniteStream = Stream.iterate(0, n -> n + 2);

// 6. 使用Stream.generate()创建无限流
Stream<Double> randomStream = Stream.generate(Math::random);

// 7. 使用集合的并行Stream
Stream<String> parallelStream = list.parallelStream();
```

### 5.4 Stream的中间操作

中间操作返回一个新的Stream，可以链式调用多个中间操作：

``java
// filter：过滤元素
List<Integer> evenNumbers = numbers.stream()
    .filter(n -> n % 2 == 0)
    .collect(Collectors.toList());

// map：转换元素
List<Integer> lengths = names.stream()
    .map(String::length)
    .collect(Collectors.toList());

// flatMap：将每个元素转换为Stream，然后扁平化为一个Stream
List<String> words = Arrays.asList("Hello World", "Java 8");
List<String> allWords = words.stream()
    .flatMap(line -> Arrays.stream(line.split(" ")))
    .collect(Collectors.toList());

// distinct：去重
List<Integer> distinctNumbers = numbers.stream()
    .distinct()
    .collect(Collectors.toList());

// sorted：排序
List<String> sortedNames = names.stream()
    .sorted()
    .collect(Collectors.toList());

// limit：限制元素数量
List<Integer> firstFiveNumbers = numbers.stream()
    .limit(5)
    .collect(Collectors.toList());

// skip：跳过前n个元素
List<Integer> afterFirstFive = numbers.stream()
    .skip(5)
    .collect(Collectors.toList());

// peek：查看元素（调试用）
List<String> peekedNames = names.stream()
    .peek(System.out::println)
    .collect(Collectors.toList());
```

### 5.5 Stream的终止操作

终止操作触发Stream的执行，并产生一个结果：

``java
// forEach：遍历元素
names.stream().forEach(System.out::println);

// collect：收集元素到集合
List<String> collectedNames = names.stream()
    .filter(s -> s.length() > 3)
    .collect(Collectors.toList());

Set<String> collectedSet = names.stream()
    .collect(Collectors.toSet());

Map<Integer, List<String>> groupedByNameLength = names.stream()
    .collect(Collectors.groupingBy(String::length));

// count：计数
long count = names.stream()
    .filter(s -> s.startsWith("A"))
    .count();

// anyMatch：是否有任何元素匹配
boolean anyStartsWithA = names.stream()
    .anyMatch(s -> s.startsWith("A"));

// allMatch：是否所有元素都匹配
boolean allNonEmpty = names.stream()
    .allMatch(s -> !s.isEmpty());

// noneMatch：是否没有元素匹配
boolean noneStartsWithZ = names.stream()
    .noneMatch(s -> s.startsWith("Z"));

// findFirst：找到第一个元素
Optional<String> first = names.stream()
    .findFirst();

// findAny：找到任意一个元素（在并行流中可能更快）
Optional<String> any = names.parallelStream()
    .findAny();

// reduce：归约操作
int sum = numbers.stream()
    .reduce(0, Integer::sum);

Optional<String> concatenated = names.stream()
    .reduce((a, b) -> a + ", " + b);

// min和max：最小值和最大值
Optional<Integer> min = numbers.stream()
    .min(Integer::compareTo);

Optional<String> max = names.stream()
    .max(String::compareTo);
```

### 5.6 Stream的高级收集器

`Collectors`类提供了丰富的收集器实现：

``java
// joining：连接字符串
String joined = names.stream()
    .collect(Collectors.joining(", "));

// summingInt：计算总和
int totalLength = names.stream()
    .collect(Collectors.summingInt(String::length));

// averagingInt：计算平均值
double averageLength = names.stream()
    .collect(Collectors.averagingInt(String::length));

// summarizingInt：获取汇总信息
IntSummaryStatistics stats = names.stream()
    .collect(Collectors.summarizingInt(String::length));
System.out.println("最小值: " + stats.getMin());
System.out.println("最大值: " + stats.getMax());
System.out.println("平均值: " + stats.getAverage());
System.out.println("总和: " + stats.getSum());
System.out.println("数量: " + stats.getCount());

// groupingBy：分组
Map<Integer, List<String>> byLength = names.stream()
    .collect(Collectors.groupingBy(String::length));

// partitioningBy：分区（只能按布尔值分区）
Map<Boolean, List<Integer>> partitioned = numbers.stream()
    .collect(Collectors.partitioningBy(n -> n % 2 == 0));

// mapping：映射后收集
Map<Integer, List<String>> mappedGrouping = names.stream()
    .collect(Collectors.groupingBy(
        String::length,
        Collectors.mapping(String::toUpperCase, Collectors.toList())
    ));
```

### 5.7 并行Stream

``java
// 创建并行Stream
Stream<String> parallelStream = names.parallelStream();
Stream<String> parallelStream2 = names.stream().parallel();

// 检查是否是并行Stream
boolean isParallel = stream.isParallel();

// 转换为顺序Stream
Stream<String> sequentialStream = parallelStream.sequential();

// 使用并行Stream进行操作（适合CPU密集型任务）
List<String> processedNames = names.parallelStream()
    .filter(s -> s.length() > 3)
    .map(String::toUpperCase)
    .collect(Collectors.toList());
```

## 6. Optional

### 6.1 什么是Optional

`Optional<T>`是一个可以包含或不包含非null值的容器对象，它旨在避免空指针异常（NullPointerException）。

### 6.2 创建Optional对象

``java
// 创建空的Optional
Optional<String> empty = Optional.empty();

// 创建包含值的Optional
Optional<String> of = Optional.of("Hello"); // 如果参数为null，将抛出NullPointerException

// 创建可能为null的Optional
Optional<String> ofNullable = Optional.ofNullable(null); // 安全处理可能为null的值
```

### 6.3 Optional的基本操作

``java
// isPresent：检查值是否存在
if (optional.isPresent()) {
    String value = optional.get();
    System.out.println("Value: " + value);
}

// ifPresent：如果值存在则执行操作
optional.ifPresent(System.out::println);

// get：获取值（如果值不存在，将抛出NoSuchElementException）
String value = optional.get();

// orElse：如果值不存在则返回默认值
String result = optional.orElse("Default");

// orElseGet：如果值不存在则通过Supplier获取默认值
String result = optional.orElseGet(() -> generateDefaultValue());

// orElseThrow：如果值不存在则抛出指定异常
String result = optional.orElseThrow(() -> new IllegalArgumentException("Value not present"));
```

### 6.4 Optional的映射和过滤

``java
// map：如果值存在，则应用映射函数
Optional<Integer> length = optional.map(String::length);

// flatMap：如果值存在，则应用返回Optional的映射函数
Optional<String> upperCase = optional.flatMap(s -> Optional.ofNullable(s.toUpperCase()));

// filter：如果值存在并且满足条件，则返回该值，否则返回空Optional
Optional<String> filtered = optional.filter(s -> s.length() > 3);
```

### 6.5 Optional的高级用法

``java
// ifPresentOrElse：Java 9+，如果值存在则执行第一个操作，否则执行第二个操作
optional.ifPresentOrElse(
    System.out::println,  // 值存在时执行
    () -> System.out.println("Value not present")  // 值不存在时执行
);

// or：Java 9+，如果值存在则返回当前Optional，否则返回由Supplier生成的Optional
Optional<String> result = optional.or(() -> Optional.of("Default"));

// stream：Java 9+，将Optional转换为Stream（如果值存在，Stream包含一个元素，否则为空Stream）
List<String> list = optional.stream().collect(Collectors.toList());
```

### 6.6 Optional的使用建议

- **不要**直接使用`get()`方法，应先检查值是否存在
- **不要**将`Optional`用作字段或方法参数
- **不要**在条件语句中使用`isPresent()`，而是使用`ifPresent()`、`orElse()`等方法
- **正确**使用链式调用处理Optional值

## 7. 接口默认方法和静态方法

### 7.1 默认方法

Java 8允许在接口中定义默认方法（使用`default`关键字），这样可以在不破坏现有实现的情况下向接口添加新方法。

``java
interface MyInterface {
    void abstractMethod(); // 抽象方法
    
    default void defaultMethod() {
        System.out.println("This is a default method");
    }
}

class MyClass implements MyInterface {
    @Override
    public void abstractMethod() {
        System.out.println("Implemented abstract method");
    }
    
    // 可以选择覆盖默认方法
    @Override
    public void defaultMethod() {
        System.out.println("Overridden default method");
    }
}
```

### 7.2 静态方法

Java 8也允许在接口中定义静态方法：

``java
interface MyInterface {
    static void staticMethod() {
        System.out.println("This is a static method in interface");
    }
}

// 直接通过接口名调用静态方法
MyInterface.staticMethod();
```

### 7.3 解决默认方法冲突

当一个类实现多个接口，且这些接口有相同签名的默认方法时，需要解决冲突：

``java
interface InterfaceA {
    default void method() {
        System.out.println("InterfaceA method");
    }
}

interface InterfaceB {
    default void method() {
        System.out.println("InterfaceB method");
    }
}

// 必须显式覆盖冲突的方法
class MyClass implements InterfaceA, InterfaceB {
    @Override
    public void method() {
        // 可以选择调用某个接口的默认方法
        InterfaceA.super.method();
        // 或者提供自己的实现
        System.out.println("MyClass method");
    }
}
```

## 8. 日期和时间API (java.time)

### 8.1 新日期时间API的特点

Java 8引入了全新的日期时间API（JSR-310），它解决了旧API的许多问题：

- **不可变性**：新API的类都是不可变的，线程安全
- **清晰的职责**：不同类型处理不同的日期时间概念
- **更丰富的功能**：提供了更多操作日期时间的方法
- **时区支持**：更好的时区处理

### 8.2 核心类

``java
// LocalDate：表示日期（年-月-日）
LocalDate today = LocalDate.now();
LocalDate birthday = LocalDate.of(1990, 5, 15);

// LocalTime：表示时间（时:分:秒）
LocalTime now = LocalTime.now();
LocalTime meeting = LocalTime.of(14, 30);

// LocalDateTime：表示日期和时间
LocalDateTime dateTime = LocalDateTime.now();
LocalDateTime specificDateTime = LocalDateTime.of(2023, 10, 1, 10, 30);

// ZonedDateTime：带时区的日期和时间
ZonedDateTime zonedDateTime = ZonedDateTime.now();
ZonedDateTime nycTime = ZonedDateTime.now(ZoneId.of("America/New_York"));

// Instant：表示时间戳
Instant instant = Instant.now();
```

### 8.3 日期时间操作

``java
// 日期计算
LocalDate tomorrow = LocalDate.now().plusDays(1);
LocalDate lastMonth = LocalDate.now().minusMonths(1);

// 日期比较
boolean isAfter = LocalDate.now().isAfter(birthday);
boolean isBefore = LocalDate.now().isBefore(LocalDate.of(2030, 1, 1));

// 检查闰年
boolean isLeapYear = LocalDate.now().isLeapYear();

// 计算两个日期之间的天数
long daysBetween = ChronoUnit.DAYS.between(birthday, LocalDate.now());

// 格式化日期时间
DateTimeFormatter formatter = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss");
String formatted = dateTime.format(formatter);

// 解析日期时间
LocalDateTime parsed = LocalDateTime.parse("2023-10-01 10:30:00", formatter);
```

### 8.4 函数式编程与日期时间API

``java
// 使用TemporalAdjusters调整日期
LocalDate firstDayOfNextMonth = LocalDate.now()
    .with(TemporalAdjusters.firstDayOfNextMonth());

LocalDate lastDayOfMonth = LocalDate.now()
    .with(TemporalAdjusters.lastDayOfMonth());

// 使用函数式方法处理日期范围
List<LocalDate> datesInRange = Stream.iterate(startDate, date -> date.plusDays(1))
    .limit(ChronoUnit.DAYS.between(startDate, endDate) + 1)
    .collect(Collectors.toList());

// 过滤工作日
List<LocalDate> workdays = datesInRange.stream()
    .filter(date -> {
        DayOfWeek day = date.getDayOfWeek();
        return day != DayOfWeek.SATURDAY && day != DayOfWeek.SUNDAY;
    })
    .collect(Collectors.toList());
```

## 9. 函数式编程的设计模式

### 9.1 策略模式

函数式编程简化了策略模式的实现：

``java
// 使用函数式接口定义策略
@FunctionalInterface
interface PaymentStrategy {
    void pay(double amount);
}

// 不同的策略实现
class PaymentService {
    void processPayment(double amount, PaymentStrategy strategy) {
        strategy.pay(amount);
    }
}

// 使用Lambda表达式提供策略
PaymentService service = new PaymentService();
service.processPayment(100.0, amount -> System.out.println("Paying $" + amount + " via PayPal"));
service.processPayment(100.0, amount -> System.out.println("Paying $" + amount + " via Credit Card"));
```

### 9.2 命令模式

``java
// 使用函数式接口定义命令
@FunctionalInterface
interface Command {
    void execute();
}

// 命令执行器
class CommandExecutor {
    void executeCommand(Command command) {
        command.execute();
    }
}

// 使用Lambda表达式提供命令
CommandExecutor executor = new CommandExecutor();
executor.executeCommand(() -> System.out.println("Opening file"));
executor.executeCommand(() -> System.out.println("Saving file"));
```

### 9.3 观察者模式

``java
// 使用函数式接口定义观察者
@FunctionalInterface
interface Observer<T> {
    void update(T data);
}

// 可观察对象
class Observable<T> {
    private final List<Observer<T>> observers = new ArrayList<>();
    
    void registerObserver(Observer<T> observer) {
        observers.add(observer);
    }
    
    void notifyObservers(T data) {
        observers.forEach(observer -> observer.update(data));
    }
}

// 使用Lambda表达式创建观察者
Observable<String> observable = new Observable<>();
observable.registerObserver(data -> System.out.println("Observer 1 received: " + data));
observable.registerObserver(data -> System.out.println("Observer 2 received: " + data));
observable.notifyObservers("Hello, Observers!");
```

### 9.4 模板方法模式

``java
// 模板方法
abstract class AlgorithmTemplate {
    public final void algorithm() {
        step1();
        step2(); // 可以被子类覆盖
        step3();
    }
    
    private void step1() {
        System.out.println("Step 1: Initialization");
    }
    
    protected abstract void step2();
    
    private void step3() {
        System.out.println("Step 3: Finalization");
    }
}

// 使用函数式接口和Lambda简化
class FunctionalTemplate {
    public void execute(Runnable step2) {
        System.out.println("Step 1: Initialization");
        step2.run();
        System.out.println("Step 3: Finalization");
    }
}

// 使用
FunctionalTemplate template = new FunctionalTemplate();
template.execute(() -> System.out.println("Custom Step 2 implementation"));
```

## 10. 函数式编程的最佳实践

### 10.1 不可变性

``java
// 使用不可变集合
List<String> immutableList = List.of("a", "b", "c"); // Java 9+
// 或者
List<String> immutableList2 = Collections.unmodifiableList(
    new ArrayList<>(Arrays.asList("a", "b", "c")));

// 使用不可变类
public final class ImmutablePerson {
    private final String name;
    private final int age;
    private final List<String> hobbies;
    
    public ImmutablePerson(String name, int age, List<String> hobbies) {
        this.name = name;
        this.age = age;
        // 防御性复制
        this.hobbies = Collections.unmodifiableList(
            new ArrayList<>(hobbies));
    }
    
    public String getName() { return name; }
    public int getAge() { return age; }
    public List<String> getHobbies() { return hobbies; }
}
```

### 10.2 函数组合

``java
// 函数组合
Function<Integer, Integer> addOne = x -> x + 1;
Function<Integer, Integer> multiplyByTwo = x -> x * 2;

// 先加1，再乘2
Function<Integer, Integer> addOneThenMultiplyByTwo = addOne.andThen(multiplyByTwo);
System.out.println(addOneThenMultiplyByTwo.apply(5)); // 12

// 先乘2，再加1
Function<Integer, Integer> multiplyByTwoThenAddOne = addOne.compose(multiplyByTwo);
System.out.println(multiplyByTwoThenAddOne.apply(5)); // 11

// 谓词组合
Predicate<Integer> isEven = x -> x % 2 == 0;
Predicate<Integer> isGreaterThan10 = x -> x > 10;

// 偶数且大于10
Predicate<Integer> isEvenAndGreaterThan10 = isEven.and(isGreaterThan10);

// 偶数或大于10
Predicate<Integer> isEvenOrGreaterThan10 = isEven.or(isGreaterThan10);

// 不是偶数
Predicate<Integer> isOdd = isEven.negate();
```

### 10.3 使用Optional避免空指针

``java
// 不推荐的写法
if (user != null) {
    Address address = user.getAddress();
    if (address != null) {
        String city = address.getCity();
        if (city != null) {
            return city.toUpperCase();
        }
    }
    return "UNKNOWN";
}

// 推荐的写法（使用Optional）
return Optional.ofNullable(user)
    .map(User::getAddress)
    .map(Address::getCity)
    .map(String::toUpperCase)
    .orElse("UNKNOWN");
```

### 10.4 使用Stream进行数据处理

``java
// 不推荐的写法
List<String> result = new ArrayList<>();
for (Person person : people) {
    if (person.getAge() > 18) {
        String name = person.getName().toUpperCase();
        if (name.startsWith("J")) {
            result.add(name);
        }
    }
}
Collections.sort(result);

// 推荐的写法（使用Stream）
List<String> result = people.stream()
    .filter(p -> p.getAge() > 18)
    .map(p -> p.getName().toUpperCase())
    .filter(name -> name.startsWith("J"))
    .sorted()
    .collect(Collectors.toList());
```

### 10.5 避免过度使用Lambda表达式

Lambda表达式虽然简洁，但如果过于复杂，会降低代码的可读性。对于复杂的逻辑，应该考虑使用方法引用或提取为单独的方法。

## 11. 常见面试问题

### 11.1 基础概念

1. **什么是函数式编程？Java是如何支持函数式编程的？**
   - 函数式编程是一种将计算视为数学函数求值的编程范式，强调不可变性和无副作用
   - Java 8通过引入Lambda表达式、函数式接口、方法引用、Stream API等特性支持函数式编程

2. **什么是Lambda表达式？它的语法是什么？**
   - Lambda表达式是一个匿名函数，允许将函数作为参数传递
   - 语法：`(parameters) -> expression` 或 `(parameters) -> { statements; }`

3. **什么是函数式接口？Java 8中有哪些内置的函数式接口？**
   - 函数式接口是只包含一个抽象方法的接口，用`@FunctionalInterface`注解标记
   - 内置接口包括：`Predicate`, `Consumer`, `Function`, `Supplier`, `UnaryOperator`, `BinaryOperator`等

### 11.2 实现和应用

4. **方法引用有哪几种类型？请举例说明。**
   - 静态方法引用：`ClassName::staticMethodName`
   - 实例方法引用：`instance::instanceMethodName`
   - 对象方法引用：`ClassName::instanceMethodName`
   - 构造方法引用：`ClassName::new`

5. **Stream API的特点是什么？它有哪些主要操作？**
   - 特点：不存储数据、不修改源数据、延迟执行、可并行
   - 中间操作：filter, map, flatMap, distinct, sorted, limit, skip等
   - 终止操作：forEach, collect, count, anyMatch, allMatch, noneMatch, findFirst, findAny, reduce, min, max等

6. **Optional类的作用是什么？如何使用它避免空指针异常？**
   - Optional是一个可以包含或不包含非null值的容器对象，用于避免空指针异常
   - 使用map, flatMap, filter等方法链式处理可能为null的值，使用orElse, orElseGet, orElseThrow等提供默认值或处理缺失情况

### 11.3 高级应用

7. **Java 8中的接口默认方法和静态方法有什么作用？**
   - 默认方法允许在接口中提供方法实现，使得接口可以向后兼容地演进
   - 静态方法允许在接口中定义工具方法，提供更完整的接口功能

8. **如何在Java中实现函数组合？**
   - 使用Function接口的andThen和compose方法
   - 使用Predicate接口的and, or, negate方法

9. **Stream的并行处理和顺序处理有什么区别？什么时候应该使用并行Stream？**
   - 并行Stream使用多线程进行处理，可以利用多核处理器提高性能
   - 适合CPU密集型任务，且数据量较大时使用并行Stream
   - IO密集型任务或数据量小时，并行处理的线程开销可能超过其带来的性能提升

## 12. 快速入门代码示例

### 12.1 完整的函数式编程示例

``java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;

// 示例类：Person
class Person {
    private String name;
    private int age;
    private String city;
    private List<String> hobbies;
    
    public Person(String name, int age, String city, List<String> hobbies) {
        this.name = name;
        this.age = age;
        this.city = city;
        this.hobbies = hobbies;
    }
    
    public String getName() { return name; }
    public int getAge() { return age; }
    public String getCity() { return city; }
    public List<String> getHobbies() { return hobbies; }
    
    @Override
    public String toString() {
        return "Person{name='",', age=" + age + ", city='",', hobbies=" + hobbies + "}";
    }
}

// 自定义函数式接口
@FunctionalInterface
interface PersonFilter {
    boolean test(Person person);
}

// 主类
public class FunctionalProgrammingExample {
    public static void main(String[] args) {
        // 创建示例数据
        List<Person> people = Arrays.asList(
            new Person("Alice", 28, "New York", Arrays.asList("Reading", "Hiking")),
            new Person("Bob", 32, "Boston", Arrays.asList("Swimming", "Cycling")),
            new Person("Charlie", 24, "Chicago", Arrays.asList("Running", "Cooking")),
            new Person("David", 35, "New York", Arrays.asList("Fishing", "Golf")),
            new Person("Eva", 29, "Boston", Arrays.asList("Dancing", "Painting")),
            new Person("Frank", 40, "Chicago", Arrays.asList("Photography", "Hiking")),
            new Person("Grace", 26, "New York", Arrays.asList("Yoga", "Reading")),
            new Person("Henry", 33, "Boston", Arrays.asList("Cooking", "Cycling"))
        );
        
        System.out.println("=== 1. Lambda表达式示例 ===");
        // 使用Lambda表达式作为Runnable
        Runnable task = () -> System.out.println("Hello from Lambda!");
        task.run();
        
        // 使用Lambda表达式实现自定义函数式接口
        PersonFilter ageFilter = p -> p.getAge() > 30;
        PersonFilter cityFilter = p -> p.getCity().equals("New York");
        
        System.out.println("\n=== 2. 函数式接口示例 ===");
        // Predicate：检查是否是纽约人且年龄大于30
        Predicate<Person> isNewYorkAdult = 
            p -> p.getCity().equals("New York") && p.getAge() > 30;
        
        // Function：获取名字长度
        Function<Person, Integer> nameLengthFunction = p -> p.getName().length();
        
        // Consumer：打印人员信息
        Consumer<Person> printPerson = p -> 
            System.out.println(p.getName() + " (" + p.getAge() + ") from " + p.getCity());
        
        // Supplier：生成随机年龄的Person
        Supplier<Person> randomPersonSupplier = () -> 
            new Person("Random", (int)(Math.random() * 50) + 18, "Random City", 
                       Collections.singletonList("Random Hobby"));
        
        System.out.println("\n=== 3. 方法引用示例 ===");
        // 静态方法引用
        Function<String, Integer> parseInt = Integer::parseInt;
        
        // 实例方法引用
        String prefix = "Hello, ";
        Function<String, String> greet = prefix::concat;
        
        // 对象方法引用
        BiPredicate<String, String> contains = String::contains;
        
        // 构造方法引用
        Supplier<List<String>> listSupplier = ArrayList<String>::new;
        
        System.out.println("\n=== 4. Stream API 基本操作 ===");
        // 过滤年龄大于30的人
        List<Person> adults = people.stream()
            .filter(p -> p.getAge() > 30)
            .collect(Collectors.toList());
        System.out.println("Adults (age > 30):");
        adults.forEach(System.out::println);
        
        // 提取所有人的名字并转换为大写
        List<String> upperCaseNames = people.stream()
            .map(p -> p.getName().toUpperCase())
            .collect(Collectors.toList());
        System.out.println("\nNames in uppercase: " + upperCaseNames);
        
        // 计算平均年龄
        double averageAge = people.stream()
            .mapToInt(Person::getAge)
            .average()
            .orElse(0);
        System.out.println("\nAverage age: " + averageAge);
        
        System.out.println("\n=== 5. Stream API 高级操作 ===");
        // 按城市分组
        Map<String, List<Person>> peopleByCity = people.stream()
            .collect(Collectors.groupingBy(Person::getCity));
        System.out.println("People by city:");
        peopleByCity.forEach((city, cityPeople) -> {
            System.out.println("\n" + city + ":");
            cityPeople.forEach(System.out::println);
        });
        
        // 找出每个城市年龄最大的人
        Map<String, Optional<Person>> oldestByCity = people.stream()
            .collect(Collectors.groupingBy(
                Person::getCity,
                Collectors.maxBy(Comparator.comparingInt(Person::getAge))
            ));
        System.out.println("\nOldest person in each city:");
        oldestByCity.forEach((city, oldestPerson) ->
            oldestPerson.ifPresent(p -> 
                System.out.println(city + ": " + p.getName() + " (" + p.getAge() + ")")
            )
        );
        
        // 获取所有爱好的集合（去重）
        Set<String> allHobbies = people.stream()
            .flatMap(p -> p.getHobbies().stream())
            .collect(Collectors.toSet());
        System.out.println("\nAll hobbies: " + allHobbies);
        
        // 计算每个爱好的人数
        Map<String, Long> hobbyCounts = people.stream()
            .flatMap(p -> p.getHobbies().stream())
            .collect(Collectors.groupingBy(h -> h, Collectors.counting()));
        System.out.println("\nHobby counts:");
        hobbyCounts.forEach((hobby, count) -> 
            System.out.println(hobby + ": " + count)
        );
        
        System.out.println("\n=== 6. Optional 示例 ===");
        // 查找名字为"David"的人
        Optional<Person> david = people.stream()
            .filter(p -> p.getName().equals("David"))
            .findFirst();
        
        // 安全地处理结果
        david.ifPresent(p -> System.out.println("Found David: " + p));
        
        // 查找名字为"John"的人，并提供默认消息
        String johnMessage = people.stream()
            .filter(p -> p.getName().equals("John"))
            .findFirst()
            .map(p -> "Found John: " + p)
            .orElse("John not found");
        System.out.println(johnMessage);
        
        // 链式调用：获取第一个纽约人的第一个爱好
        String firstHobbyOfNYPerson = people.stream()
            .filter(p -> p.getCity().equals("New York"))
            .findFirst()
            .map(Person::getHobbies)
            .filter(hobbies -> !hobbies.isEmpty())
            .map(hobbies -> hobbies.get(0))
            .orElse("No hobby found");
        System.out.println("First hobby of a New York person: " + firstHobbyOfNYPerson);
        
        System.out.println("\n=== 7. 函数组合示例 ===");
        // 函数组合：先获取名字，再转大写，再获取长度
        Function<Person, String> getName = Person::getName;
        Function<String, String> toUpperCase = String::toUpperCase;
        Function<String, Integer> getLength = String::length;
        
        Function<Person, Integer> nameLengthInUpperCase = getName
            .andThen(toUpperCase)
            .andThen(getLength);
        
        people.forEach(p -> 
            System.out.println(p.getName() + ": " + nameLengthInUpperCase.apply(p))
        );
        
        // 谓词组合：年龄大于25且在纽约或波士顿
        Predicate<Person> ageAbove25 = p -> p.getAge() > 25;
        Predicate<Person> inNYOrBoston = p -> 
            p.getCity().equals("New York") || p.getCity().equals("Boston");
        
        Predicate<Person> complexFilter = ageAbove25.and(inNYOrBoston);
        
        System.out.println("\nPeople over 25 in NY or Boston:");
        people.stream()
            .filter(complexFilter)
            .forEach(System.out::println);
    }
}
```

### 12.2 输出结果

```
=== 1. Lambda表达式示例 ===
Hello from Lambda!

=== 2. 函数式接口示例 ===

=== 3. 方法引用示例 ===

=== 4. Stream API 基本操作 ===
Adults (age > 30):
Person{name='Bob', age=32, city='Boston', hobbies=[Swimming, Cycling]}
Person{name='David', age=35, city='New York', hobbies=[Fishing, Golf]}
Person{name='Frank', age=40, city='Chicago', hobbies=[Photography, Hiking]}
Person{name='Henry', age=33, city='Boston', hobbies=[Cooking, Cycling]}

Names in uppercase: [ALICE, BOB, CHARLIE, DAVID, EVA, FRANK, GRACE, HENRY]

Average age: 30.875

=== 5. Stream API 高级操作 ===
People by city:

New York:
Person{name='Alice', age=28, city='New York', hobbies=[Reading, Hiking]}
Person{name='David', age=35, city='New York', hobbies=[Fishing, Golf]}
Person{name='Grace', age=26, city='New York', hobbies=[Yoga, Reading]}

Boston:
Person{name='Bob', age=32, city='Boston', hobbies=[Swimming, Cycling]}
Person{name='Eva', age=29, city='Boston', hobbies=[Dancing, Painting]}
Person{name='Henry', age=33, city='Boston', hobbies=[Cooking, Cycling]}

Chicago:
Person{name='Charlie', age=24, city='Chicago', hobbies=[Running, Cooking]}
Person{name='Frank', age=40, city='Chicago', hobbies=[Photography, Hiking]}

Oldest person in each city:
New York: David (35)
Boston: Henry (33)
Chicago: Frank (40)

All hobbies: [Photography, Reading, Cooking, Hiking, Running, Swimming, Yoga, Painting, Dancing, Cycling, Fishing, Golf]

Hobby counts:
Photography: 1
Reading: 2
Cooking: 2
Hiking: 2
Running: 1
Swimming: 1
Yoga: 1
Painting: 1
Dancing: 1
Cycling: 2
Fishing: 1
Golf: 1

=== 6. Optional 示例 ===
Found David: Person{name='David', age=35, city='New York', hobbies=[Fishing, Golf]}
John not found
First hobby of a New York person: Reading

=== 7. 函数组合示例 ===
Alice: 5
Bob: 3
Charlie: 7
David: 5
Eva: 3
Frank: 5
Grace: 5
Henry: 5

People over 25 in NY or Boston:
Person{name='Alice', age=28, city='New York', hobbies=[Reading, Hiking]}
Person{name='Bob', age=32, city='Boston', hobbies=[Swimming, Cycling]}
Person{name='David', age=35, city='New York', hobbies=[Fishing, Golf]}
Person{name='Eva', age=29, city='Boston', hobbies=[Dancing, Painting]}
Person{name='Grace', age=26, city='New York', hobbies=[Yoga, Reading]}
Person{name='Henry', age=33, city='Boston', hobbies=[Cooking, Cycling]}
```

## 13. 总结

Java 8引入的函数式编程特性为Java开发带来了新的编程范式和可能性。通过Lambda表达式、函数式接口、方法引用、Stream API等特性，Java开发者可以编写更简洁、更灵活、更易于理解和维护的代码。

关键要点：

- Lambda表达式允许将函数作为参数传递，简化了代码
- 函数式接口定义了函数的类型，是Lambda表达式的目标类型
- 方法引用是Lambda表达式的简化形式，提高了代码可读性
- Stream API提供了强大的数据处理能力，支持链式操作和并行处理
- Optional类帮助避免空指针异常，提高代码健壮性
- 接口默认方法和静态方法增强了接口的功能和演进能力

掌握Java函数式编程是现代Java开发的重要技能，它不仅可以提高开发效率，还可以使代码更加清晰和健壮。通过与传统的面向对象编程结合，函数式编程为Java应用程序带来了更好的设计和性能。

# Java函数式编程知识点

## 核心概念速查

### 1. 函数式编程基础概念
- **定义**：一种编程范式，将计算视为函数的求值，强调函数的使用和组合
- **核心原则**：
  - **不可变性**：避免改变状态和可变数据
  - **纯函数**：相同输入总是产生相同输出，无副作用
  - **函数是一等公民**：函数可以作为参数传递、作为返回值、赋值给变量
  - **避免副作用**：函数不应修改外部状态
- **Java中的函数式编程**：从Java 8开始引入Lambda表达式、Stream API和函数式接口

### 2. Lambda表达式
``java
// Lambda表达式语法：(parameters) -> expression
// 或者：(parameters) -> { statements; }

// 传统匿名内部类方式
Runnable runnable1 = new Runnable() {
    @Override
    public void run() {
        System.out.println("Hello from anonymous class");
    }
};

// Lambda表达式方式
Runnable runnable2 = () -> System.out.println("Hello from lambda");

// 带参数的Lambda表达式
Comparator<String> comparator1 = new Comparator<String>() {
    @Override
    public int compare(String a, String b) {
        return a.compareTo(b);
    }
};

Comparator<String> comparator2 = (a, b) -> a.compareTo(b);

// 带多行语句的Lambda表达式
Consumer<String> consumer1 = new Consumer<String>() {
    @Override
    public void accept(String s) {
        System.out.println("Processing: " + s);
        // 更多处理逻辑
    }
};

Consumer<String> consumer2 = s -> {
    System.out.println("Processing: " + s);
    // 更多处理逻辑
};

// 方法引用 - Lambda表达式的简化形式
List<String> names = Arrays.asList("Alice", "Bob", "Charlie");

// Lambda表达式
names.forEach(name -> System.out.println(name));

// 方法引用
names.forEach(System.out::println);

// 静态方法引用
names.stream().map(String::valueOf).forEach(System.out::println);

// 实例方法引用
names.stream().map(String::toUpperCase).forEach(System.out::println);

// 构造方法引用
List<String> nameList = names.stream()
    .map(ArrayList::new)
    .collect(Collectors.toList());
```

### 3. 函数式接口
```java
// 函数式接口：只有一个抽象方法的接口
@FunctionalInterface
public interface Calculator {
    int calculate(int a, int b);
}

// 常用内置函数式接口
// Predicate<T> - 接受一个参数，返回boolean
Predicate<Integer> isEven = x -> x % 2 == 0;
System.out.println(isEven.test(4)); // true

// Function<T,R> - 接受一个T类型参数，返回R类型结果
Function<String, Integer> strLength = str -> str.length();
System.out.println(strLength.apply("Hello")); // 5

// Consumer<T> - 接受一个T类型参数，无返回值
Consumer<String> printer = System.out::println;
printer.accept("Hello World");

// Supplier<T> - 无参数，返回T类型结果
Supplier<Double> randomValue = Math::random;
System.out.println(randomValue.get());

// UnaryOperator<T> - 接受一个T类型参数，返回T类型结果
UnaryOperator<Integer> square = x -> x * x;
System.out.println(square.apply(5)); // 25

// BinaryOperator<T> - 接受两个T类型参数，返回T类型结果
BinaryOperator<Integer> add = (a, b) -> a + b;
System.out.println(add.apply(3, 4)); // 7

// 自定义函数式接口
@FunctionalInterface
public interface TriFunction<A, B, C, R> {
    R apply(A a, B b, C c);
}

TriFunction<Integer, Integer, Integer, Integer> sum = (a, b, c) -> a + b + c;
System.out.println(sum.apply(1, 2, 3)); // 6
```

### 4. Stream API
```java
import java.util.*;
import java.util.stream.*;
import java.util.function.*;

// 创建Stream
List<String> names = Arrays.asList("Alice", "Bob", "Charlie", "David", "Eve");

// 从集合创建
Stream<String> stream1 = names.stream();

// 从数组创建
String[] array = {"a", "b", "c"};
Stream<String> stream2 = Arrays.stream(array);

// 创建无限流
Stream<Integer> infiniteStream = Stream.iterate(0, n -> n + 2);
infiniteStream.limit(10).forEach(System.out::println); // 0, 2, 4, 6, 8...

// 创建随机数流
Stream<Double> randomStream = Stream.generate(Math::random);
randomStream.limit(5).forEach(System.out::println);

// 中间操作（惰性求值）
List<Integer> numbers = Arrays.asList(1, 2, 3, 4, 5, 6, 7, 8, 9, 10);

// filter - 过滤
List<Integer> evenNumbers = numbers.stream()
    .filter(n -> n % 2 == 0)
    .collect(Collectors.toList());

// map - 转换
List<Integer> squaredNumbers = numbers.stream()
    .map(n -> n * n)
    .collect(Collectors.toList());

// flatMap - 扁平化
List<List<Integer>> listOfLists = Arrays.asList(
    Arrays.asList(1, 2),
    Arrays.asList(3, 4),
    Arrays.asList(5, 6)
);

List<Integer> flattened = listOfLists.stream()
    .flatMap(List::stream)
    .collect(Collectors.toList()); // [1, 2, 3, 4, 5, 6]

// distinct - 去重
List<Integer> duplicates = Arrays.asList(1, 2, 2, 3, 3, 4);
List<Integer> distinct = duplicates.stream()
    .distinct()
    .collect(Collectors.toList()); // [1, 2, 3, 4]

// sorted - 排序
List<String> unsorted = Arrays.asList("banana", "apple", "cherry");
List<String> sorted = unsorted.stream()
    .sorted()
    .collect(Collectors.toList()); // [apple, banana, cherry]

// limit - 限制数量
List<Integer> firstFive = numbers.stream()
    .limit(5)
    .collect(Collectors.toList()); // [1, 2, 3, 4, 5]

// skip - 跳过元素
List<Integer> skipThree = numbers.stream()
    .skip(3)
    .collect(Collectors.toList()); // [4, 5, 6, 7, 8, 9, 10]

// peek - 调试中间结果
List<Integer> result = numbers.stream()
    .filter(n -> n > 5)
    .peek(n -> System.out.println("Filtered value: " + n))
    .map(n -> n * 2)
    .peek(n -> System.out.println("Mapped value: " + n))
    .collect(Collectors.toList());

// 终端操作（及早求值）
// forEach - 遍历
names.stream().forEach(System.out::println);

// collect - 收集
List<String> filteredNames = names.stream()
    .filter(name -> name.startsWith("A"))
    .collect(Collectors.toList());

// 转换为Set
Set<String> nameSet = names.stream()
    .collect(Collectors.toSet());

// 转换为Map
Map<String, Integer> nameLengthMap = names.stream()
    .collect(Collectors.toMap(
        name -> name,           // key mapper
        name -> name.length()   // value mapper
    ));

// joining - 连接字符串
String joined = names.stream()
    .collect(Collectors.joining(", ", "[", "]")); // [Alice, Bob, Charlie, David, Eve]

// reduce - 归约
Optional<Integer> sum = numbers.stream()
    .reduce((a, b) -> a + b);

int total = numbers.stream()
    .reduce(0, (a, b) -> a + b);

// 统计操作
Optional<Integer> max = numbers.stream().max(Integer::compareTo);
Optional<Integer> min = numbers.stream().min(Integer::compareTo);
long count = numbers.stream().count();
IntSummaryStatistics stats = numbers.stream()
    .collect(Collectors.summarizingInt(Integer::intValue));
```

### 5. Optional类
```java
import java.util.Optional;

// 创建Optional
Optional<String> optional1 = Optional.empty();           // 空Optional
Optional<String> optional2 = Optional.of("Hello");       // 包含非null值
Optional<String> optional3 = Optional.ofNullable(null);  // 可能为null的值

// 检查值是否存在
if (optional2.isPresent()) {
    System.out.println("Value: " + optional2.get());
}

// 使用ifPresent
optional2.ifPresent(value -> System.out.println("Value: " + value));

// 提供默认值
String value = optional3.orElse("Default Value");
String value2 = optional3.orElseGet(() -> "Generated Default");
// String value3 = optional3.orElseThrow(() -> new RuntimeException("Value not present"));

// 转换值
Optional<String> upperCase = optional2.map(String::toUpperCase);
Optional<Integer> length = optional2.map(String::length);

// 扁平化转换
Optional<Optional<String>> optionalOptional = Optional.of(Optional.of("Hello"));
Optional<String> flat = optionalOptional.flatMap(opt -> opt);

// 过滤值
Optional<Integer> evenNumber = Optional.of(4)
    .filter(n -> n % 2 == 0);

// 链式操作
String result = Optional.of("hello")
    .filter(s -> s.length() > 3)
    .map(String::toUpperCase)
    .orElse("DEFAULT");
```

## 常见面试问题

### 1. Lambda表达式与匿名内部类的区别？
答：Lambda表达式与匿名内部类的主要区别：

```java
// 1. 语法简洁性
// 匿名内部类
Runnable runnable1 = new Runnable() {
    @Override
    public void run() {
        System.out.println("Anonymous class");
    }
};

// Lambda表达式
Runnable runnable2 = () -> System.out.println("Lambda");

// 2. this关键字的指向
public class Example {
    public void method() {
        // 匿名内部类中的this指向匿名类本身
        Runnable anonymous = new Runnable() {
            @Override
            public void run() {
                System.out.println(this.getClass()); // class Example$1
            }
        };
        
        // Lambda表达式中的this指向外部类
        Runnable lambda = () -> {
            System.out.println(this.getClass()); // class Example
        };
    }
}

// 3. 编译后的字节码不同
// 匿名内部类会生成额外的class文件
// Lambda表达式通过invokedynamic指令实现

// 4. 性能差异
// Lambda表达式通常有更好的性能，特别是在多次调用时
```

### 2. Stream的中间操作和终端操作有什么区别？
答：
- **中间操作**：返回一个新的Stream，可以链式调用，惰性求值
- **终端操作**：触发实际计算，返回结果或产生副作用

```java
List<String> names = Arrays.asList("Alice", "Bob", "Charlie");

// 中间操作（不会立即执行）
Stream<String> stream = names.stream()
    .filter(name -> name.length() > 3)  // 中间操作
    .map(String::toUpperCase);          // 中间操作

// 终端操作（触发执行）
List<String> result = stream
    .collect(Collectors.toList());      // 终端操作

// 错误示例：没有终端操作，不会执行任何计算
names.stream()
    .filter(name -> name.length() > 3)
    .map(String::toUpperCase);
// 这些操作都不会执行！

// 正确示例：有终端操作
names.stream()
    .filter(name -> name.length() > 3)
    .map(String::toUpperCase)
    .forEach(System.out::println);      // 终端操作，会执行所有操作
```

### 3. parallel()并行流的使用场景和注意事项？
答：并行流适用于CPU密集型任务，但需要注意以下几点：

```java
List<Integer> numbers = IntStream.range(1, 1000000)
    .boxed()
    .collect(Collectors.toList());

// 串行流
long serialStart = System.currentTimeMillis();
long serialResult = numbers.stream()
    .mapToLong(this::compute-intensive-operation)
    .sum();
long serialEnd = System.currentTimeMillis();

// 并行流
long parallelStart = System.currentTimeMillis();
long parallelResult = numbers.parallelStream()
    .mapToLong(this::compute-intensive-operation)
    .sum();
long parallelEnd = System.currentTimeMillis();

// 适用场景：
// 1. 大数据集处理
// 2. CPU密集型操作
// 3. 无状态操作
// 4. 可结合的操作（满足结合律）

// 注意事项：
// 1. 线程安全问题
List<Integer> list = new ArrayList<>();
numbers.parallelStream().forEach(list::add); // 非线程安全！

// 正确做法
List<Integer> safeList = Collections.synchronizedList(new ArrayList<>());
numbers.parallelStream().forEach(safeList::add);

// 或者使用collect
List<Integer> collected = numbers.parallelStream()
    .collect(Collectors.toList());

// 2. 有状态操作的陷阱
// 错误示例
AtomicInteger counter = new AtomicInteger(0);
numbers.parallelStream()
    .map(n -> n + counter.incrementAndGet()) // 有状态操作
    .forEach(System.out::println);

// 3. 性能不一定更好
// 小数据集或简单操作可能反而更慢
List<Integer> smallList = Arrays.asList(1, 2, 3, 4, 5);
smallList.parallelStream() // 可能比stream()慢
    .map(n -> n * 2)
    .collect(Collectors.toList());
```

### 4. 函数式接口与普通接口的区别？
答：函数式接口是只包含一个抽象方法的接口：

```java
// 函数式接口
@FunctionalInterface
public interface Calculator {
    int calculate(int a, int b);
    // 可以有默认方法
    default void printResult(int result) {
        System.out.println("Result: " + result);
    }
    // 可以有静态方法
    static boolean isPositive(int value) {
        return value > 0;
    }
    // 可以有Object类的方法
    boolean equals(Object obj);
}

// 普通接口
public interface Service {
    void method1();
    void method2();
    default void commonMethod() {
        System.out.println("Common method");
    }
}

// 错误的函数式接口定义
@FunctionalInterface
public interface InvalidFunctionalInterface {
    void method1(); // 抽象方法1
    void method2(); // 抽象方法2 - 编译错误！
}
```

### 5. Optional如何避免NullPointerException？
答：Optional通过显式处理null值来避免空指针异常：

```java
// 传统方式容易出现NullPointerException
public String getUserEmail(User user) {
    return user.getAddress().getContact().getEmail(); // 可能抛出NPE
}

// 使用Optional避免NPE
public Optional<String> getUserEmailSafe(User user) {
    return Optional.ofNullable(user)
        .map(User::getAddress)
        .map(Address::getContact)
        .map(Contact::getEmail);
}

// 使用示例
Optional<String> emailOpt = getUserEmailSafe(user);
if (emailOpt.isPresent()) {
    String email = emailOpt.get();
    // 处理email
}

// 更好的方式
emailOpt.ifPresent(email -> {
    // 处理email
});

// 提供默认值
String email = getUserEmailSafe(user)
    .orElse("default@example.com");

// 抛出异常
String email = getUserEmailSafe(user)
    .orElseThrow(() -> new IllegalArgumentException("Email not found"));
```

## 最佳实践

### 1. Lambda表达式最佳实践
```java
// 1. 保持简洁
// 不好的做法
Function<String, Integer> bad = (String s) -> {
    return s.length();
};

// 好的做法
Function<String, Integer> good = String::length;

// 2. 避免复杂逻辑
// 不好的做法
List<String> names = Arrays.asList("Alice", "Bob", "Charlie");
names.stream()
    .map(name -> {
        // 复杂的业务逻辑
        if (name.length() > 5) {
            return name.toUpperCase();
        } else {
            return name.toLowerCase();
        }
    })
    .forEach(System.out::println);

// 好的做法
names.stream()
    .map(this::processName)
    .forEach(System.out::println);

private String processName(String name) {
    if (name.length() > 5) {
        return name.toUpperCase();
    } else {
        return name.toLowerCase();
    }
}

// 3. 使用方法引用
// 不好的做法
names.forEach(name -> System.out.println(name));

// 好的做法
names.forEach(System.out::println);

// 4. 避免副作用
// 不好的做法
List<String> result = new ArrayList<>();
names.stream()
    .filter(name -> name.length() > 3)
    .forEach(result::add); // 副作用！

// 好的做法
List<String> result = names.stream()
    .filter(name -> name.length() > 3)
    .collect(Collectors.toList());
```

### 2. Stream API最佳实践
```java
// 1. 选择正确的收集器
// 不好的做法
List<String> result = names.stream()
    .filter(name -> name.length() > 3)
    .collect(ArrayList::new, ArrayList::add, ArrayList::addAll);

// 好的做法
List<String> result = names.stream()
    .filter(name -> name.length() > 3)
    .collect(Collectors.toList());

// 2. 避免重复流操作
// 不好的做法
long count = names.stream().count();
List<String> filtered = names.stream()
    .filter(name -> name.length() > 3)
    .collect(Collectors.toList());

// 好的做法
Map<Boolean, List<String>> partitioned = names.stream()
    .collect(Collectors.partitioningBy(name -> name.length() > 3));
List<String> filtered = partitioned.get(true);
long count = names.size();

// 3. 合理使用并行流
// 适用于大数据集和CPU密集型操作
List<BigInteger> primes = IntStream.range(1, 1000000)
    .parallel()
    .mapToObj(BigInteger::valueOf)
    .filter(BigInteger::isProbablePrime)
    .collect(Collectors.toList());

// 4. 使用teeing收集器（Java 12+）
// 同时进行两种归约操作
String result = names.stream()
    .collect(Collectors.teeing(
        Collectors.minBy(Comparator.naturalOrder()),
        Collectors.maxBy(Comparator.naturalOrder()),
        (min, max) -> min.orElse("") + "," + max.orElse("")
    ));
```

### 3. Optional最佳实践
```java
// 1. 不要将Optional用作方法参数
// 不好的做法
public void badMethod(Optional<String> optionalParam) {
    // ...
}

// 好的做法
public void goodMethod(String param) {
    // ...
}

// 2. 不要直接调用get()
// 不好的做法
Optional<String> optional = getString();
String value = optional.get(); // 可能抛出NoSuchElementException

// 好的做法
String value = optional.orElse("default");

// 3. 正确使用Optional返回值
public Optional<String> findUserEmail(Long userId) {
    // 查找用户邮箱
    return Optional.ofNullable(userRepository.findById(userId))
        .map(User::getEmail);
}

// 4. 链式操作
public String getUserDisplayName(Long userId) {
    return findUserEmail(userId)
        .map(email -> email.substring(0, email.indexOf('@')))
        .map(String::toUpperCase)
        .orElse("Guest");
}
```

### 4. 函数式编程设计原则
```java
// 1. 编写纯函数
// 不好的做法 - 有副作用
private int counter = 0;
public int impureFunction(int x) {
    counter++; // 修改外部状态
    return x * 2;
}

// 好的做法 - 纯函数
public int pureFunction(int x) {
    return x * 2; // 相同输入总是产生相同输出
}

// 2. 避免共享可变状态
// 不好的做法
List<Integer> sharedList = new ArrayList<>();

public void badPractice() {
    IntStream.range(1, 1000)
        .parallel()
        .forEach(sharedList::add); // 线程不安全
}

// 好的做法
public List<Integer> goodPractice() {
    return IntStream.range(1, 1000)
        .parallel()
        .boxed()
        .collect(Collectors.toList()); // 线程安全
}

// 3. 使用不可变对象
// 不好的做法
public class MutableUser {
    private String name;
    private int age;
    
    // getter和setter...
}

// 好的做法
public final class ImmutableUser {
    private final String name;
    private final int age;
    
    public ImmutableUser(String name, int age) {
        this.name = name;
        this.age = age;
    }
    
    public String getName() { return name; }
    public int getAge() { return age; }
    
    public ImmutableUser withName(String newName) {
        return new ImmutableUser(newName, this.age);
    }
}
```

## 快速入门提示

1. **环境要求**：
   ```bash
   # 需要Java 8或更高版本
   java -version
   javac -version
   ```

2. **第一个Lambda表达式**：
   ```java
   import java.util.*;
   
   public class LambdaExample {
       public static void main(String[] args) {
           List<String> names = Arrays.asList("Alice", "Bob", "Charlie");
           
           // 传统方式
           Collections.sort(names, new Comparator<String>() {
               @Override
               public int compare(String a, String b) {
                   return a.compareTo(b);
               }
           });
           
           // Lambda表达式
           Collections.sort(names, (a, b) -> a.compareTo(b));
           
           // 方法引用
           Collections.sort(names, String::compareTo);
       }
   }
   ```

3. **第一个Stream示例**：
   ```java
   import java.util.*;
   import java.util.stream.*;
   
   public class StreamExample {
       public static void main(String[] args) {
           List<Integer> numbers = Arrays.asList(1, 2, 3, 4, 5, 6, 7, 8, 9, 10);
           
           // 找出所有偶数并求和
           int sum = numbers.stream()
               .filter(n -> n % 2 == 0)
               .mapToInt(Integer::intValue)
               .sum();
           
           System.out.println("偶数之和: " + sum); // 30
       }
   }
   ```

4. **学习路径**：
   - 理解Lambda表达式语法和使用场景
   - 掌握常用函数式接口（Predicate、Function、Consumer、Supplier）
   - 学习Stream API的各种操作
   - 实践Optional类的使用
   - 理解并行流的使用场景和注意事项
   - 学习函数式编程设计原则

5. **推荐资源**：
   - 《Java 8实战》
   - Oracle官方Java文档
   - 《函数式编程思想》
   - Java官方教程中的Lambda表达式和Stream API部分
