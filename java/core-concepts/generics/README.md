# Java 泛型 (Generics)

## 1. 基本概念

**泛型（Generics）**是Java 5引入的一项重要特性，它允许在定义类、接口和方法时使用类型参数（type parameters）。泛型的主要目的是提供编译时类型安全检查，避免运行时类型转换错误，同时减少代码中的类型转换。

### 1.1 泛型的核心优势

- **编译时类型安全**：在编译时就能发现类型错误，而不是等到运行时才抛出异常
- **消除类型转换**：不需要在代码中进行显式的类型转换，使代码更加简洁
- **代码复用**：可以编写适用于多种类型的通用代码
- **更好的API文档**：通过泛型声明，可以清晰地表达代码的意图和类型约束

## 2. 泛型的基本语法

### 2.1 泛型类

```java
public class Box<T> {
    private T t;
    
    public void set(T t) {
        this.t = t;
    }
    
    public T get() {
        return t;
    }
}
```

### 2.2 泛型接口

```java
public interface List<E> {
    void add(E element);
    E get(int index);
    // 其他方法
}
```

### 2.3 泛型方法

```java
public class GenericMethodExample {
    public <T> T genericMethod(T t) {
        return t;
    }
    
    // 静态泛型方法
    public static <E> void printArray(E[] array) {
        for (E element : array) {
            System.out.print(element + " ");
        }
        System.out.println();
    }
}
```

### 2.4 使用泛型

```java
// 使用泛型类
Box<String> stringBox = new Box<>();
stringBox.set("Hello, Generics!");
String value = stringBox.get(); // 不需要类型转换

// 使用泛型方法
Integer[] intArray = {1, 2, 3, 4, 5};
GenericMethodExample.printArray(intArray); // 输出: 1 2 3 4 5

String[] stringArray = {"Hello", "World"};
GenericMethodExample.printArray(stringArray); // 输出: Hello World
```

## 3. 泛型的类型参数

### 3.1 类型参数命名约定

虽然Java语言允许使用任何有效的标识符作为类型参数，但通常遵循以下命名约定：

- **T**：表示一般的类型参数（Type）
- **E**：表示集合中的元素类型（Element）
- **K**：表示映射中的键类型（Key）
- **V**：表示映射中的值类型（Value）
- **N**：表示数值类型（Number）
- **S, U, V**：表示多个类型参数

### 3.2 多类型参数

```java
public class Pair<K, V> {
    private K key;
    private V value;
    
    public Pair(K key, V value) {
        this.key = key;
        this.value = value;
    }
    
    public K getKey() { return key; }
    public V getValue() { return value; }
}
```

## 4. 泛型的边界

### 4.1 上界通配符（extends）

上界通配符限制泛型只能是某个特定类型或其子类型。

```java
// 定义一个泛型类，类型参数必须是Number或其子类
public class NumberCalculator<T extends Number> {
    public double sum(T a, T b) {
        return a.doubleValue() + b.doubleValue();
    }
}

// 使用
NumberCalculator<Integer> intCalc = new NumberCalculator<>();
System.out.println(intCalc.sum(5, 10)); // 15.0

NumberCalculator<Double> doubleCalc = new NumberCalculator<>();
System.out.println(doubleCalc.sum(5.5, 10.5)); // 16.0

// NumberCalculator<String> stringCalc = new NumberCalculator<>(); // 编译错误，String不是Number的子类
```

### 4.2 下界通配符（super）

下界通配符限制泛型只能是某个特定类型或其父类型。

```java
public class Container<T> {
    private T value;
    
    public void set(T value) {
        this.value = value;
    }
    
    public T get() {
        return value;
    }
}

// 使用下界通配符的方法
public static void addNumbers(List<? super Integer> list) {
    for (int i = 1; i <= 10; i++) {
        list.add(i);
    }
}

// 调用方法
List<Integer> intList = new ArrayList<>();
addNumbers(intList); // 有效

List<Number> numList = new ArrayList<>();
addNumbers(numList); // 有效

List<Object> objList = new ArrayList<>();
addNumbers(objList); // 有效

// List<Double> doubleList = new ArrayList<>();
// addNumbers(doubleList); // 编译错误，Double不是Integer的父类
```

## 5. 通配符

### 5.1 无界通配符（?）

无界通配符表示任何类型都可以接受。

```java
public static void printList(List<?> list) {
    for (Object element : list) {
        System.out.print(element + " ");
    }
    System.out.println();
}

// 可以接受任何类型的List
printList(Arrays.asList(1, 2, 3)); // 输出: 1 2 3
printList(Arrays.asList("a", "b", "c")); // 输出: a b c
printList(Arrays.asList(true, false)); // 输出: true false
```

### 5.2 通配符的限制

使用通配符时，有些操作是允许的，有些操作是不允许的：

```java
public static void demonstrateWildcardRestrictions(List<?> list) {
    // 允许的操作：获取元素（会被视为Object类型）
    Object element = list.get(0);
    System.out.println(element);
    
    // 允许的操作：调用不依赖于泛型类型的方法
    int size = list.size();
    System.out.println("List size: " + size);
    
    // 不允许的操作：添加非null元素
    // list.add("new element"); // 编译错误
    
    // 允许的操作：添加null
    list.add(null);
    
    // 允许的操作：移除元素
    list.remove(0);
}
```

## 6. 类型擦除

### 6.1 什么是类型擦除

Java泛型是在编译时实现的，在运行时，泛型类型信息会被擦除，这就是所谓的**类型擦除（Type Erasure）**。

类型擦除的规则：
1. 对于没有指定边界的类型参数，将其替换为`Object`
2. 对于有指定上界的类型参数，将其替换为上界类型
3. 桥接方法（Bridge Methods）会被生成以保持多态性

### 6.2 类型擦除示例

```java
// 编译前
public class Box<T> {
    private T value;
    
    public void set(T value) {
        this.value = value;
    }
    
    public T get() {
        return value;
    }
}

// 编译后（类型擦除后）
public class Box {
    private Object value;
    
    public void set(Object value) {
        this.value = value;
    }
    
    public Object get() {
        return value;
    }
}
```

```java
// 编译前
public class NumberBox<T extends Number> {
    private T value;
    
    public void set(T value) {
        this.value = value;
    }
    
    public T get() {
        return value;
    }
}

// 编译后（类型擦除后）
public class NumberBox {
    private Number value;
    
    public void set(Number value) {
        this.value = value;
    }
    
    public Number get() {
        return value;
    }
}
```

### 6.3 类型擦除带来的限制

1. **不能创建泛型数组**
```java
// 编译错误
// List<String>[] stringLists = new List<String>[10];

// 可以使用通配符数组
List<?>[] wildcardLists = new List<?>[10];
```

2. **不能使用基本类型作为类型参数**
```java
// 编译错误
// List<int> intList = new ArrayList<>();

// 必须使用包装类
List<Integer> integerList = new ArrayList<>();
```

3. **不能在静态上下文中引用类型参数**
```java
public class GenericClass<T> {
    // 编译错误
    // private static T staticField;
    
    // 编译错误
    // public static T staticMethod() {
    //     return null;
    // }
}
```

4. **不能使用instanceof检查泛型类型**
```java
// 编译错误
// if (obj instanceof List<String>) {}

// 可以使用无界通配符
if (obj instanceof List<?>) {
    List<?> list = (List<?>) obj;
    // 处理list
}
```

## 7. 泛型的高级用法

### 7.1 泛型方法和类型推断

Java 7引入了菱形操作符（<>），Java 8进一步改进了类型推断，使泛型方法的调用更加简洁。

```java
// Java 7前
Box<String> stringBox = new Box<String>();

// Java 7及以后（菱形操作符）
Box<String> stringBox = new Box<>();

// 泛型方法调用
public static <T> Box<T> createBox(T value) {
    Box<T> box = new Box<>();
    box.set(value);
    return box;
}

// 调用泛型方法
Box<String> stringBox = createBox("Hello"); // 自动推断类型参数为String
Box<Integer> intBox = createBox(42); // 自动推断类型参数为Integer
```

### 7.2 递归类型参数

递归类型参数是指类型参数引用了包含它的类型本身。

```java
public interface Comparable<T> {
    int compareTo(T o);
}

// 递归类型参数示例
public class Person implements Comparable<Person> {
    private String name;
    private int age;
    
    // 构造函数、getter和setter省略
    
    @Override
    public int compareTo(Person other) {
        return this.age - other.age;
    }
}
```

### 7.3 泛型与继承的关系

泛型类之间的继承关系与它们的类型参数无关。

```java
// Integer是Number的子类
Integer integer = new Integer(42);
Number number = integer; // 合法

// 但List<Integer>不是List<Number>的子类
List<Integer> integerList = new ArrayList<>();
// List<Number> numberList = integerList; // 编译错误

// 可以使用通配符解决这个问题
List<? extends Number> numberList = integerList; // 合法
```

## 8. 泛型的应用场景

### 8.1 集合框架

Java集合框架是泛型最广泛的应用场景。

```java
// 使用泛型的集合
List<String> names = new ArrayList<>();
names.add("Alice");
names.add("Bob");
String name = names.get(0); // 不需要类型转换

Map<Integer, String> idToName = new HashMap<>();
idToName.put(1, "Alice");
idToName.put(2, "Bob");
String nameById = idToName.get(1); // 不需要类型转换
```

### 8.2 自定义数据结构

```java
// 自定义泛型栈
public class GenericStack<T> {
    private List<T> elements;
    
    public GenericStack() {
        elements = new ArrayList<>();
    }
    
    public void push(T element) {
        elements.add(element);
    }
    
    public T pop() {
        if (elements.isEmpty()) {
            throw new IllegalStateException("Stack is empty");
        }
        return elements.remove(elements.size() - 1);
    }
    
    public boolean isEmpty() {
        return elements.isEmpty();
    }
}

// 使用
GenericStack<Integer> intStack = new GenericStack<>();
intStack.push(1);
intStack.push(2);
int value = intStack.pop(); // 2
```

### 8.3 工具类方法

```java
public class ArrayUtils {
    public static <T> List<T> arrayToList(T[] array) {
        return Arrays.asList(array);
    }
    
    public static <T> void swap(T[] array, int i, int j) {
        T temp = array[i];
        array[i] = array[j];
        array[j] = temp;
    }
    
    public static <T extends Comparable<T>> T max(T[] array) {
        if (array == null || array.length == 0) {
            throw new IllegalArgumentException("Array is null or empty");
        }
        
        T max = array[0];
        for (int i = 1; i < array.length; i++) {
            if (array[i].compareTo(max) > 0) {
                max = array[i];
            }
        }
        return max;
    }
}
```

## 9. 最佳实践

### 9.1 尽可能使用泛型

使用泛型可以提供类型安全，减少错误，并使代码更加清晰。

### 9.2 使用有界通配符提高API灵活性

```java
// 更好的API设计
public static void printNumbers(List<? extends Number> numbers) {
    for (Number number : numbers) {
        System.out.print(number + " ");
    }
    System.out.println();
}

// 可以接受List<Integer>, List<Double>, List<Number>等
```

### 9.3 优先考虑泛型方法而非泛型类

如果只是单个方法需要使用泛型，而不是整个类，那么使用泛型方法会更加简洁和灵活。

### 9.4 避免过度使用通配符

虽然通配符提供了灵活性，但过度使用会使代码难以理解和维护。

### 9.5 记住类型擦除的存在

了解类型擦除的限制，避免在运行时尝试获取泛型类型信息。

## 10. 常见面试问题

### 10.1 基础概念

1. **什么是Java泛型？它的主要目的是什么？**
   - 泛型是Java 5引入的特性，允许在定义类、接口和方法时使用类型参数
   - 主要目的是提供编译时类型安全检查，避免运行时类型转换错误，减少代码中的类型转换

2. **泛型的类型擦除是什么意思？**
   - 类型擦除是指Java泛型在编译时将泛型类型信息移除，在运行时不保留泛型类型参数
   - 对于无界泛型，替换为Object；对于有界泛型，替换为上界类型

### 10.2 实现和应用

3. **什么是通配符？有哪些类型的通配符？**
   - 通配符（?）是一种特殊的类型参数，表示未知类型
   - 主要类型：无界通配符（?）、上界通配符（? extends T）、下界通配符（? super T）

4. **上界通配符（extends）和下界通配符（super）有什么区别？**
   - 上界通配符（? extends T）：表示类型必须是T或T的子类，用于安全地读取数据
   - 下界通配符（? super T）：表示类型必须是T或T的父类，用于安全地写入数据

5. **为什么不能创建泛型数组？**
   - 由于类型擦除，在运行时无法确定泛型数组的具体类型
   - 这可能导致数组存储检查失效，从而破坏类型安全

### 10.3 高级应用

6. **泛型类和泛型方法的区别是什么？**
   - 泛型类在类级别定义类型参数，整个类中的方法都可以使用这些类型参数
   - 泛型方法在方法级别定义类型参数，只有该方法可以使用这些类型参数，更加灵活

7. **什么是PECS原则？**
   - PECS：Producer Extends, Consumer Super
   - 如果一个集合是生产者（提供数据），使用? extends T
   - 如果一个集合是消费者（接收数据），使用? super T

8. **Java泛型与C++模板的区别？**
   - Java泛型在编译时进行类型擦除，而C++模板在编译时为每个类型实例生成单独的代码
   - Java泛型只允许引用类型作为类型参数，而C++模板允许任何类型
   - Java泛型具有运行时类型安全检查，而C++模板没有

## 11. 快速入门代码示例

### 11.1 完整的泛型类和方法示例

```java
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

// 泛型类示例
class Box<T> {
    private T content;
    
    public void setContent(T content) {
        this.content = content;
    }
    
    public T getContent() {
        return content;
    }
    
    @Override
    public String toString() {
        return "Box{content=" + content + "}";
    }
}

// 有界泛型类示例
class NumberProcessor<T extends Number> {
    public double sum(T a, T b) {
        return a.doubleValue() + b.doubleValue();
    }
    
    public double average(List<T> numbers) {
        double sum = 0;
        for (T number : numbers) {
            sum += number.doubleValue();
        }
        return sum / numbers.size();
    }
}

// 泛型工具类示例
class GenericUtils {
    // 泛型方法示例
    public static <T> List<T> convertArrayToList(T[] array) {
        return Arrays.asList(array);
    }
    
    // 静态泛型方法示例
    public static <T extends Comparable<T>> T findMax(List<T> list) {
        if (list == null || list.isEmpty()) {
            throw new IllegalArgumentException("List cannot be null or empty");
        }
        
        T max = list.get(0);
        for (T element : list) {
            if (element.compareTo(max) > 0) {
                max = element;
            }
        }
        return max;
    }
    
    // 通配符方法示例
    public static void printList(List<?> list) {
        for (Object element : list) {
            System.out.print(element + " ");
        }
        System.out.println();
    }
}

// 主类
public class GenericExample {
    public static void main(String[] args) {
        // 使用泛型类
        Box<String> stringBox = new Box<>();
        stringBox.setContent("Hello, Generics!");
        System.out.println(stringBox);
        
        Box<Integer> intBox = new Box<>();
        intBox.setContent(42);
        System.out.println(intBox);
        
        // 使用有界泛型类
        NumberProcessor<Integer> intProcessor = new NumberProcessor<>();
        System.out.println("Sum of 5 and 10: " + intProcessor.sum(5, 10));
        
        List<Integer> numbers = Arrays.asList(1, 2, 3, 4, 5);
        System.out.println("Average: " + intProcessor.average(numbers));
        
        // 使用泛型方法
        String[] names = {"Alice", "Bob", "Charlie"};
        List<String> nameList = GenericUtils.convertArrayToList(names);
        System.out.println("Converted list: " + nameList);
        
        // 使用静态泛型方法
        Integer maxNumber = GenericUtils.findMax(numbers);
        System.out.println("Max number: " + maxNumber);
        
        // 使用通配符方法
        System.out.print("Printing number list: ");
        GenericUtils.printList(numbers);
        
        System.out.print("Printing name list: ");
        GenericUtils.printList(nameList);
    }
}
```

### 11.2 输出结果

```
Box{content=Hello, Generics!}
Box{content=42}
Sum of 5 and 10: 15.0
Average: 3.0
Converted list: [Alice, Bob, Charlie]
Max number: 5
Printing number list: 1 2 3 4 5 
Printing name list: Alice Bob Charlie 
```

## 12. 总结

Java泛型是一项强大的特性，它提供了编译时类型安全，减少了类型转换，并使代码更加简洁和可复用。通过合理使用泛型，我们可以编写更加健壮和灵活的代码。

关键要点：

- 泛型允许在定义类、接口和方法时使用类型参数
- 泛型的主要优势是编译时类型安全和减少类型转换
- 通配符（?）、上界通配符（? extends T）和下界通配符（? super T）提供了灵活性
- 类型擦除是Java泛型实现的重要特性，了解其限制有助于正确使用泛型
- 遵循泛型的最佳实践可以提高代码的质量和可维护性

泛型已经成为Java编程中不可或缺的一部分，特别是在集合框架和自定义数据结构的开发中。掌握泛型的使用方法对于Java开发者来说是一项基本技能。