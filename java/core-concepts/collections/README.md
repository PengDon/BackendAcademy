# Java集合框架知识点

## 核心集合接口与实现类速查

### 1. List接口
- **特点**：有序集合，允许重复元素，支持通过索引访问
- **主要实现**：
  - `ArrayList`：基于动态数组，随机访问快，增删慢（末尾增删快）
  - `LinkedList`：基于双向链表，增删快，随机访问慢
  - `Vector`：线程安全的ArrayList（不推荐使用）
- **快速示例**：
  ```java
  // ArrayList示例
  List<String> arrayList = new ArrayList<>();
  arrayList.add("Java");
  arrayList.add("Python");
  arrayList.add("Go");
  
  // 获取元素
  String first = arrayList.get(0); // "Java"
  
  // 遍历列表
  for (String lang : arrayList) {
      System.out.println(lang);
  }
  ```

### 2. Set接口
- **特点**：不允许重复元素，无序（除了TreeSet）
- **主要实现**：
  - `HashSet`：基于HashMap，无序，查找快
  - `LinkedHashSet`：继承HashSet，维护插入顺序
  - `TreeSet`：基于TreeMap，有序（自然排序或自定义排序）
- **快速示例**：
  ```java
  // HashSet示例
  Set<String> hashSet = new HashSet<>();
  hashSet.add("Apple");
  hashSet.add("Banana");
  hashSet.add("Apple"); // 重复元素，不会被添加
  
  // 遍历集合
  for (String fruit : hashSet) {
      System.out.println(fruit);
  }
  ```

### 3. Map接口
- **特点**：键值对映射，键唯一，值可重复
- **主要实现**：
  - `HashMap`：基于哈希表，无序，查找快，非线程安全
  - `LinkedHashMap`：继承HashMap，维护插入顺序
  - `TreeMap`：基于红黑树，有序（按键排序）
  - `ConcurrentHashMap`：线程安全的HashMap（推荐用于并发环境）
  - `Hashtable`：线程安全的HashMap（不推荐使用）
- **快速示例**：
  ```java
  // HashMap示例
  Map<String, Integer> map = new HashMap<>();
  map.put("Java", 1995);
  map.put("Python", 1991);
  map.put("Go", 2009);
  
  // 获取值
  Integer javaYear = map.get("Java"); // 1995
  
  // 遍历Map
  for (Map.Entry<String, Integer> entry : map.entrySet()) {
      System.out.println(entry.getKey() + ": " + entry.getValue());
  }
  ```

### 4. Queue接口
- **特点**：先进先出（FIFO）的数据结构
- **主要实现**：
  - `LinkedList`：实现了Queue接口
  - `PriorityQueue`：优先队列，基于堆结构
  - `ArrayBlockingQueue`：基于数组的有界阻塞队列
  - `LinkedBlockingQueue`：基于链表的可选有界阻塞队列
- **快速示例**：
  ```java
  // LinkedList作为Queue使用
  Queue<String> queue = new LinkedList<>();
  queue.offer("First");
  queue.offer("Second");
  queue.offer("Third");
  
  // 获取并移除队首元素
  String first = queue.poll(); // "First"
  ```

## 集合工具类

### 1. Collections
- **功能**：提供操作集合的静态方法
- **常用方法**：
  - `sort()`：排序
  - `reverse()`：反转
  - `shuffle()`：随机打乱
  - `binarySearch()`：二分查找
  - `synchronizedList/Set/Map()`：创建线程安全的集合
  - `unmodifiableList/Set/Map()`：创建不可修改的集合
- **快速示例**：
  ```java
  List<Integer> list = new ArrayList<>(Arrays.asList(3, 1, 4, 1, 5));
  Collections.sort(list); // 排序
  Collections.reverse(list); // 反转
  int index = Collections.binarySearch(list, 4); // 二分查找
  ```

### 2. Arrays
- **功能**：提供操作数组的静态方法
- **常用方法**：
  - `asList()`：将数组转换为List
  - `sort()`：排序
  - `binarySearch()`：二分查找
  - `equals()`：比较两个数组
  - `fill()`：填充数组
  - `copyOf()`：复制数组
  - `stream()`：创建流

## Java 8+ Stream API

- **概念**：函数式风格的数据处理API
- **特点**：声明式、可并行、延迟执行
- **快速示例**：
  ```java
  List<String> languages = Arrays.asList("Java", "Python", "Go", "JavaScript", "C++");
  
  // 过滤出长度大于4的语言，转大写，然后收集到新列表
  List<String> result = languages.stream()
      .filter(s -> s.length() > 4)
      .map(String::toUpperCase)
      .collect(Collectors.toList());
  
  // 输出: [PYTHON, JAVASCRIPT]
  ```

## 常见面试问题

1. **ArrayList和LinkedList的区别？**
   - 数据结构：ArrayList基于动态数组，LinkedList基于双向链表
   - 性能：ArrayList随机访问快，LinkedList增删快
   - 内存占用：LinkedList每个元素需要额外空间存储前后指针

2. **HashMap的工作原理？**
   - 基于数组+链表/红黑树实现
   - 使用哈希函数计算索引位置
   - 解决哈希冲突：链地址法（JDK 8后链表长度>8转红黑树）
   - 初始容量16，负载因子0.75

3. **HashSet如何保证元素不重复？**
   - 内部使用HashMap实现，元素作为HashMap的key
   - 依赖元素的equals()和hashCode()方法

4. **ConcurrentHashMap与Hashtable的区别？**
   - ConcurrentHashMap使用分段锁/无锁CAS，并发性能更好
   - Hashtable使用synchronized方法，性能较低
   - ConcurrentHashMap允许多线程并发读，而Hashtable不允许

## 最佳实践

1. **根据场景选择合适的集合**：
   - 频繁随机访问：ArrayList
   - 频繁增删：LinkedList
   - 快速查找不重复元素：HashSet
   - 需要排序的集合：TreeSet/TreeMap
   - 并发环境：ConcurrentHashMap/CopyOnWriteArrayList

2. **合理设置初始容量**：避免频繁扩容
3. **重写equals和hashCode**：当元素放入Set或作为Map的key时
4. **优先使用泛型**：避免类型转换错误
5. **使用增强for循环或迭代器**：避免并发修改异常
6. **Java 8+推荐使用Stream API**：代码更简洁易读

## 快速入门提示

- 掌握Collection和Map两大接口的区别与联系
- 理解各种集合实现类的底层数据结构
- 熟悉常用集合类的性能特点
- 学习使用Java 8+的Stream API进行函数式编程
- 练习编写自定义比较器实现排序