# Java 数据结构核心概念速查

## 核心概念

### 数组（Arrays）

```java
// 数组声明与初始化
public class ArrayDemo {
    public static void main(String[] args) {
        // 方式1：声明并初始化
        int[] numbers = {1, 2, 3, 4, 5};
        
        // 方式2：先声明，后初始化
        String[] names = new String[3];
        names[0] = "Alice";
        names[1] = "Bob";
        names[2] = "Charlie";
        
        // 方式3：声明时指定大小并初始化
        double[] prices = new double[3];
        prices[0] = 9.99;
        prices[1] = 19.99;
        prices[2] = 29.99;
        
        // 多维数组
        int[][] matrix = { {1, 2, 3}, {4, 5, 6}, {7, 8, 9} };
        
        // 数组遍历
        System.out.println("遍历一维数组:");
        for (int i = 0; i < numbers.length; i++) {
            System.out.print(numbers[i] + " ");
        }
        System.out.println();
        
        // 增强型for循环
        System.out.println("使用增强型for循环:");
        for (String name : names) {
            System.out.print(name + " ");
        }
    }
}
```

### 集合框架（Collection Framework）

```java
import java.util.*;

public class CollectionDemo {
    public static void main(String[] args) {
        // List接口实现类
        List<String> arrayList = new ArrayList<>();
        List<String> linkedList = new LinkedList<>();
        List<String> vector = new Vector<>();
        
        // 添加元素
        arrayList.add("Apple");
        arrayList.add("Banana");
        arrayList.add("Cherry");
        
        // 访问元素
        System.out.println("第一个元素: " + arrayList.get(0));
        
        // 修改元素
        arrayList.set(1, "Blueberry");
        
        // 移除元素
        arrayList.remove(2);
        
        // 遍历List
        for (String fruit : arrayList) {
            System.out.print(fruit + " ");
        }
        System.out.println();
        
        // Set接口实现类
        Set<String> hashSet = new HashSet<>();
        Set<String> linkedHashSet = new LinkedHashSet<>();
        Set<String> treeSet = new TreeSet<>();
        
        // 添加元素到Set
        hashSet.add("Java");
        hashSet.add("Python");
        hashSet.add("JavaScript");
        hashSet.add("Java"); // 重复元素不会被添加
        
        // 遍历Set
        System.out.println("HashSet元素:");
        for (String language : hashSet) {
            System.out.print(language + " ");
        }
        System.out.println();
        
        // Map接口实现类
        Map<String, Integer> hashMap = new HashMap<>();
        Map<String, Integer> linkedHashMap = new LinkedHashMap<>();
        Map<String, Integer> treeMap = new TreeMap<>();
        
        // 添加键值对
        hashMap.put("One", 1);
        hashMap.put("Two", 2);
        hashMap.put("Three", 3);
        
        // 获取值
        System.out.println("键'Two'对应的值: " + hashMap.get("Two"));
        
        // 检查键是否存在
        System.out.println("键'Four'是否存在: " + hashMap.containsKey("Four"));
        
        // 遍历Map
        System.out.println("HashMap键值对:");
        for (Map.Entry<String, Integer> entry : hashMap.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
    }
}
```

### ArrayList

```java
import java.util.ArrayList;
import java.util.List;

public class ArrayListDemo {
    public static void main(String[] args) {
        // 创建ArrayList
        List<Integer> numbers = new ArrayList<>();
        
        // 添加元素
        numbers.add(10);
        numbers.add(20);
        numbers.add(30);
        numbers.add(1, 15); // 在指定位置添加元素
        
        // 访问元素
        System.out.println("元素数量: " + numbers.size());
        System.out.println("索引2的元素: " + numbers.get(2));
        
        // 检查元素是否存在
        System.out.println("包含20: " + numbers.contains(20));
        System.out.println("索引位置: " + numbers.indexOf(20));
        
        // 修改元素
        numbers.set(3, 25);
        
        // 移除元素
        numbers.remove(0); // 通过索引移除
        // numbers.remove(Integer.valueOf(25)); // 通过元素值移除
        
        // 列表是否为空
        System.out.println("列表是否为空: " + numbers.isEmpty());
        
        // 转换为数组
        Object[] array = numbers.toArray();
        
        // 清空列表
        // numbers.clear();
        
        // 遍历列表
        System.out.println("ArrayList内容:");
        for (int number : numbers) {
            System.out.print(number + " ");
        }
    }
}
```

### LinkedList

```java
import java.util.LinkedList;
import java.util.List;
import java.util.Deque;

public class LinkedListDemo {
    public static void main(String[] args) {
        // 作为List使用
        List<String> list = new LinkedList<>();
        list.add("A");
        list.add("B");
        list.add("C");
        
        // 作为Deque使用（双端队列）
        Deque<String> deque = new LinkedList<>();
        
        // 添加元素到队列两端
        deque.addFirst("First");
        deque.addLast("Last");
        deque.offerFirst("OfferFirst");
        deque.offerLast("OfferLast");
        
        // 获取但不移除元素
        System.out.println("第一个元素: " + deque.getFirst());
        System.out.println("最后一个元素: " + deque.getLast());
        
        // 获取并移除元素
        System.out.println("移除第一个: " + deque.removeFirst());
        System.out.println("移除最后一个: " + deque.removeLast());
        
        // 栈操作 (LIFO - 后进先出)
        Deque<String> stack = new LinkedList<>();
        stack.push("One");
        stack.push("Two");
        stack.push("Three");
        
        System.out.println("栈大小: " + stack.size());
        System.out.println("弹出元素: " + stack.pop());
        System.out.println("弹出后大小: " + stack.size());
        
        // 队列操作 (FIFO - 先进先出)
        Deque<String> queue = new LinkedList<>();
        queue.offer("Task 1");
        queue.offer("Task 2");
        queue.offer("Task 3");
        
        System.out.println("队列出队: " + queue.poll());
        System.out.println("队列大小: " + queue.size());
    }
}
```

### HashMap

```java
import java.util.HashMap;
import java.util.Map;
import java.util.Set;
import java.util.Collection;

public class HashMapDemo {
    public static void main(String[] args) {
        // 创建HashMap
        Map<String, String> countries = new HashMap<>();
        
        // 添加键值对
        countries.put("US", "United States");
        countries.put("UK", "United Kingdom");
        countries.put("CN", "China");
        countries.put("IN", "India");
        countries.put("JP", "Japan");
        
        // 键重复时会覆盖旧值
        countries.put("US", "America");
        
        // 获取值
        System.out.println("CN: " + countries.get("CN"));
        
        // 获取不存在的键时返回默认值
        System.out.println("DE: " + countries.getOrDefault("DE", "Not Found"));
        
        // 检查键和值是否存在
        System.out.println("存在键'UK': " + countries.containsKey("UK"));
        System.out.println("存在值'India': " + countries.containsValue("India"));
        
        // 获取所有键和值
        Set<String> keys = countries.keySet();
        Collection<String> values = countries.values();
        
        System.out.println("所有键:");
        for (String key : keys) {
            System.out.print(key + " ");
        }
        System.out.println();
        
        // 遍历Map
        System.out.println("HashMap内容:");
        for (Map.Entry<String, String> entry : countries.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
        
        // Lambda表达式遍历 (Java 8+)
        System.out.println("使用Lambda遍历:");
        countries.forEach((key, value) -> System.out.println(key + ": " + value));
        
        // 移除元素
        countries.remove("JP");
        
        // 清空Map
        // countries.clear();
        
        // Map大小
        System.out.println("Map大小: " + countries.size());
    }
}
```

### HashSet

```java
import java.util.HashSet;
import java.util.Set;

public class HashSetDemo {
    public static void main(String[] args) {
        // 创建HashSet
        Set<String> fruits = new HashSet<>();
        
        // 添加元素
        fruits.add("Apple");
        fruits.add("Banana");
        fruits.add("Cherry");
        fruits.add("Date");
        fruits.add("Apple"); // 重复元素不会被添加
        
        // 元素数量
        System.out.println("集合大小: " + fruits.size());
        
        // 检查元素是否存在
        System.out.println("包含Apple: " + fruits.contains("Apple"));
        System.out.println("包含Grape: " + fruits.contains("Grape"));
        
        // 移除元素
        fruits.remove("Cherry");
        
        // 清空集合
        // fruits.clear();
        
        // 检查集合是否为空
        System.out.println("集合是否为空: " + fruits.isEmpty());
        
        // 遍历集合
        System.out.println("HashSet内容:");
        for (String fruit : fruits) {
            System.out.print(fruit + " ");
        }
        System.out.println();
        
        // 转换为数组
        Object[] array = fruits.toArray();
        String[] stringArray = fruits.toArray(new String[0]);
        
        // 创建包含指定元素的HashSet
        Set<Integer> numbers = new HashSet<>();
        numbers.add(1);
        numbers.add(2);
        numbers.add(3);
        
        // 集合操作
        Set<Integer> moreNumbers = new HashSet<>();
        moreNumbers.add(3);
        moreNumbers.add(4);
        moreNumbers.add(5);
        
        // 并集
        Set<Integer> union = new HashSet<>(numbers);
        union.addAll(moreNumbers);
        System.out.println("并集: " + union);
        
        // 交集
        Set<Integer> intersection = new HashSet<>(numbers);
        intersection.retainAll(moreNumbers);
        System.out.println("交集: " + intersection);
        
        // 差集
        Set<Integer> difference = new HashSet<>(numbers);
        difference.removeAll(moreNumbers);
        System.out.println("差集: " + difference);
    }
}
```

### TreeMap

```java
import java.util.TreeMap;
import java.util.Map;
import java.util.Comparator;

public class TreeMapDemo {
    public static void main(String[] args) {
        // 创建默认TreeMap（按键自然排序）
        Map<String, Integer> scores = new TreeMap<>();
        
        // 添加键值对
        scores.put("Alice", 95);
        scores.put("Bob", 87);
        scores.put("Charlie", 92);
        scores.put("David", 78);
        scores.put("Eva", 90);
        
        // TreeMap会按键排序
        System.out.println("默认排序(TreeMap):");
        for (Map.Entry<String, Integer> entry : scores.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
        
        // 创建自定义比较器的TreeMap（降序排序）
        Map<String, Integer> reverseSortedScores = new TreeMap<>(Comparator.reverseOrder());
        reverseSortedScores.putAll(scores);
        
        System.out.println("\n降序排序:");
        for (Map.Entry<String, Integer> entry : reverseSortedScores.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
        
        // 数值键的TreeMap
        Map<Integer, String> numberMap = new TreeMap<>();
        numberMap.put(3, "Three");
        numberMap.put(1, "One");
        numberMap.put(2, "Two");
        numberMap.put(5, "Five");
        numberMap.put(4, "Four");
        
        System.out.println("\n数字键排序:");
        for (Map.Entry<Integer, String> entry : numberMap.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
        
        // 范围视图
        System.out.println("\n范围操作:");
        System.out.println("第一个键: " + numberMap.firstKey());
        System.out.println("最后一个键: " + numberMap.lastKey());
        System.out.println("小于3的子Map: " + numberMap.headMap(3));
        System.out.println("大于等于2的子Map: " + numberMap.tailMap(2));
        System.out.println("键在2到4之间的子Map: " + numberMap.subMap(2, 5));
    }
}
```

### 队列与栈

```java
import java.util.Queue;
import java.util.LinkedList;
import java.util.PriorityQueue;
import java.util.Stack;

public class QueueAndStackDemo {
    public static void main(String[] args) {
        // 普通队列（LinkedList实现）
        Queue<String> queue = new LinkedList<>();
        
        // 添加元素
        queue.offer("Task 1");
        queue.offer("Task 2");
        queue.offer("Task 3");
        
        // 获取队首元素但不移除
        System.out.println("队首元素: " + queue.peek());
        
        // 获取并移除队首元素
        System.out.println("出队元素: " + queue.poll());
        System.out.println("出队元素: " + queue.poll());
        
        // 队列大小
        System.out.println("队列大小: " + queue.size());
        
        // 优先队列
        PriorityQueue<Integer> priorityQueue = new PriorityQueue<>();
        
        // 添加元素
        priorityQueue.offer(10);
        priorityQueue.offer(5);
        priorityQueue.offer(15);
        priorityQueue.offer(3);
        priorityQueue.offer(8);
        
        System.out.println("\n优先队列内容（最小堆）:");
        while (!priorityQueue.isEmpty()) {
            System.out.print(priorityQueue.poll() + " ");
        }
        System.out.println();
        
        // 最大优先队列
        PriorityQueue<Integer> maxPriorityQueue = new PriorityQueue<>(Comparator.reverseOrder());
        maxPriorityQueue.offer(10);
        maxPriorityQueue.offer(5);
        maxPriorityQueue.offer(15);
        
        System.out.println("最大优先队列内容:");
        while (!maxPriorityQueue.isEmpty()) {
            System.out.print(maxPriorityQueue.poll() + " ");
        }
        System.out.println();
        
        // 栈
        Stack<String> stack = new Stack<>();
        
        // 入栈
        stack.push("Element 1");
        stack.push("Element 2");
        stack.push("Element 3");
        
        // 查看栈顶元素
        System.out.println("\n栈顶元素: " + stack.peek());
        
        // 出栈
        System.out.println("出栈元素: " + stack.pop());
        System.out.println("出栈元素: " + stack.pop());
        
        // 栈大小
        System.out.println("栈大小: " + stack.size());
        
        // 检查栈是否为空
        System.out.println("栈是否为空: " + stack.isEmpty());
    }
}
```

### Collections工具类

```java
import java.util.*;

public class CollectionsDemo {
    public static void main(String[] args) {
        // 创建列表
        List<Integer> numbers = new ArrayList<>();
        numbers.add(5);
        numbers.add(1);
        numbers.add(8);
        numbers.add(3);
        numbers.add(2);
        
        System.out.println("原始列表: " + numbers);
        
        // 排序
        Collections.sort(numbers);
        System.out.println("排序后: " + numbers);
        
        // 逆序
        Collections.reverse(numbers);
        System.out.println("逆序后: " + numbers);
        
        // 打乱顺序
        Collections.shuffle(numbers);
        System.out.println("打乱后: " + numbers);
        
        // 查找最大值和最小值
        System.out.println("最大值: " + Collections.max(numbers));
        System.out.println("最小值: " + Collections.min(numbers));
        
        // 查找元素位置（二分查找，列表必须有序）
        Collections.sort(numbers);
        System.out.println("排序后的列表: " + numbers);
        int index = Collections.binarySearch(numbers, 5);
        System.out.println("元素5的位置: " + index);
        
        // 填充列表
        List<String> strings = new ArrayList<>(5);
        for (int i = 0; i < 5; i++) {
            strings.add(null);
        }
        Collections.fill(strings, "Hello");
        System.out.println("填充后的列表: " + strings);
        
        // 复制列表
        List<String> dest = new ArrayList<>(Collections.nCopies(strings.size(), ""));
        Collections.copy(dest, strings);
        System.out.println("复制的列表: " + dest);
        
        // 替换元素
        Collections.replaceAll(numbers, 5, 10);
        System.out.println("替换后的列表: " + numbers);
        
        // 创建线程安全的集合
        List<String> synchronizedList = Collections.synchronizedList(new ArrayList<>());
        Set<String> synchronizedSet = Collections.synchronizedSet(new HashSet<>());
        Map<String, String> synchronizedMap = Collections.synchronizedMap(new HashMap<>());
        
        // 创建不可修改的集合
        List<Integer> unmodifiableList = Collections.unmodifiableList(numbers);
        Set<String> unmodifiableSet = Collections.unmodifiableSet(new HashSet<>(strings));
        Map<String, String> unmodifiableMap = Collections.unmodifiableMap(new HashMap<>());
        
        // 频率统计
        System.out.println("元素3出现的次数: " + Collections.frequency(numbers, 3));
    }
}
```

## 常见面试问题

1. **ArrayList和LinkedList的区别是什么？**
   - ArrayList：基于动态数组实现，随机访问快，插入删除慢
   - LinkedList：基于双向链表实现，随机访问慢，插入删除快
   - ArrayList更适合频繁读取数据的场景，LinkedList更适合频繁修改数据的场景

2. **HashMap的工作原理是什么？**
   - HashMap基于哈希表实现，通过键的哈希码确定值的存储位置
   - JDK 8之前使用数组+链表实现，JDK 8及之后使用数组+链表+红黑树实现
   - 当链表长度超过阈值（8）时，将链表转换为红黑树以提高查询效率
   - 默认初始容量为16，负载因子为0.75

3. **HashMap和HashTable的区别是什么？**
   - 线程安全：HashTable是线程安全的，HashMap不是
   - 键值允许：HashTable不允许键或值为null，HashMap允许
   - 性能：HashMap性能更好，HashTable因为同步操作性能较低
   - 继承关系：HashTable继承自Dictionary，HashMap继承自AbstractMap

4. **TreeMap、HashMap和LinkedHashMap的区别是什么？**
   - HashMap：基于哈希表，无序
   - LinkedHashMap：继承自HashMap，维护元素插入顺序
   - TreeMap：基于红黑树，按键排序

5. **HashSet如何实现去重？**
   - HashSet内部使用HashMap实现，将元素作为HashMap的键，值为常量
   - 利用HashMap键的唯一性来保证元素不重复
   - 依赖元素的equals()和hashCode()方法来判断相等性

6. **ConcurrentHashMap如何实现线程安全？**
   - JDK 7使用分段锁（ReentrantLock + Segment + HashEntry）
   - JDK 8及之后使用CAS + synchronized + Node数组
   - 支持并发读写，比HashTable性能更好

7. **Java中的集合框架层次结构是什么？**
   - Collection接口是所有集合的根接口
   - Collection的主要子接口：List、Set、Queue
   - Map接口与Collection并列，是键值对的集合

8. **什么是快速失败（fail-fast）和安全失败（fail-safe）？**
   - 快速失败：在迭代过程中如果修改了集合结构，立即抛出ConcurrentModificationException
   - 安全失败：迭代器在集合的副本上进行操作，不会抛出异常，但可能不是最新数据
   - ArrayList、HashMap等是快速失败的，CopyOnWriteArrayList是安全失败的

## 最佳实践

1. **选择合适的集合类型**
   - 需要快速随机访问：ArrayList
   - 需要频繁插入删除：LinkedList
   - 需要去重：HashSet
   - 需要有序集合：TreeSet或LinkedHashSet
   - 需要键值映射：HashMap
   - 需要有序的键值映射：TreeMap

2. **避免使用原始集合类型**
   - 使用泛型确保类型安全，避免运行时异常
   - 示例：List<String> 而不是 List

3. **初始化时指定容量**
   - 对于已知或预估大小的集合，初始化时指定容量可以减少扩容操作
   - 示例：new ArrayList<>(100)

4. **优先使用接口而非实现类**
   - 编程面向接口，不面向实现
   - 示例：List<String> list = new ArrayList<>()

5. **使用增强型for循环或迭代器**
   - 避免使用索引访问，提高代码可读性
   - 示例：for (String item : list) { ... }

6. **谨慎处理null值**
   - HashSet允许null值，TreeSet不允许
   - HashMap允许一个null键和多个null值，HashTable不允许

7. **线程安全考虑**
   - 单线程环境：优先使用非线程安全集合，性能更好
   - 多线程环境：考虑使用ConcurrentHashMap、CopyOnWriteArrayList等并发集合，或通过Collections.synchronizedXxx()方法创建线程安全集合

8. **重写equals和hashCode方法**
   - 当自定义对象作为HashMap的键或HashSet的元素时，必须正确重写equals和hashCode方法
   - 确保两个相等的对象具有相同的哈希码

## 快速入门提示

- 了解各种集合类型的基本特性和适用场景
- 熟悉泛型的使用，确保类型安全
- 学习集合的常用操作：添加、删除、查找、遍历等
- 掌握集合工具类Collections的常用方法
- 理解集合的线程安全性问题
- 了解集合的性能特性，选择合适的集合类型
- 正确实现自定义对象的equals和hashCode方法