# Java 反射机制核心概念速查

## 核心概念

### 反射基础

```java
import java.lang.reflect.*;

// 获取Class对象的三种方式
Class<?> class1 = String.class;
Class<?> class2 = "hello".getClass();
Class<?> class3 = Class.forName("java.lang.String");

// 获取类的基本信息
String className = class1.getName(); // 完整类名
String simpleName = class1.getSimpleName(); // 简单类名
Package pkg = class1.getPackage(); // 包信息
boolean isInterface = class1.isInterface(); // 是否为接口
boolean isArray = class1.isArray(); // 是否为数组
boolean isPrimitive = class1.isPrimitive(); // 是否为基本类型
```

### 构造方法反射

```java
import java.lang.reflect.*;

// 获取所有构造方法
Constructor<?>[] constructors = String.class.getDeclaredConstructors();
for (Constructor<?> constructor : constructors) {
    System.out.println(constructor);
}

// 获取特定构造方法并创建实例
try {
    // 获取String(char[])构造方法
    Constructor<String> constructor = String.class.getConstructor(char[].class);
    // 创建实例
    String str = constructor.newInstance(new char[]{'H', 'e', 'l', 'l', 'o'});
    System.out.println(str); // 输出: Hello
} catch (Exception e) {
    e.printStackTrace();
}
```

### 方法反射

```java
import java.lang.reflect.*;

// 获取所有方法（包括继承的方法）
Method[] methods = String.class.getMethods();
for (Method method : methods) {
    System.out.println(method.getName());
}

// 获取特定方法并调用
try {
    // 获取String的length()方法
    Method lengthMethod = String.class.getMethod("length");
    // 调用方法
    String str = "Hello";
    int length = (int) lengthMethod.invoke(str);
    System.out.println(length); // 输出: 5
    
    // 获取String的substring(int, int)方法
    Method substringMethod = String.class.getMethod("substring", int.class, int.class);
    String result = (String) substringMethod.invoke(str, 1, 4);
    System.out.println(result); // 输出: ell
} catch (Exception e) {
    e.printStackTrace();
}
```

### 字段反射

```java
import java.lang.reflect.*;

class Person {
    private String name;
    public int age;
    
    public Person(String name, int age) {
        this.name = name;
        this.age = age;
    }
}

// 获取字段并访问/修改值
try {
    Person person = new Person("Alice", 30);
    
    // 获取公共字段
    Field ageField = Person.class.getField("age");
    System.out.println(ageField.getInt(person)); // 输出: 30
    ageField.setInt(person, 31);
    System.out.println(person.age); // 输出: 31
    
    // 获取私有字段（需要设置访问权限）
    Field nameField = Person.class.getDeclaredField("name");
    nameField.setAccessible(true); // 设置可访问
    System.out.println(nameField.get(person)); // 输出: Alice
    nameField.set(person, "Bob");
    System.out.println(nameField.get(person)); // 输出: Bob
} catch (Exception e) {
    e.printStackTrace();
}
```

### 注解反射

```java
import java.lang.annotation.*;
import java.lang.reflect.*;

// 定义注解
@Retention(RetentionPolicy.RUNTIME)
@Target(ElementType.METHOD)
@interface MyAnnotation {
    String value();
    int count() default 1;
}

class AnnotationDemo {
    @MyAnnotation(value = "Hello", count = 3)
    public void annotatedMethod() {
        // 方法体
    }
}

// 获取和使用注解
try {
    Method method = AnnotationDemo.class.getMethod("annotatedMethod");
    
    if (method.isAnnotationPresent(MyAnnotation.class)) {
        MyAnnotation annotation = method.getAnnotation(MyAnnotation.class);
        System.out.println(annotation.value()); // 输出: Hello
        System.out.println(annotation.count()); // 输出: 3
    }
} catch (Exception e) {
    e.printStackTrace();
}
```

### 数组反射

```java
import java.lang.reflect.*;

// 创建数组
try {
    // 创建大小为5的String数组
    Object array = Array.newInstance(String.class, 5);
    // 设置数组元素
    Array.set(array, 0, "Hello");
    Array.set(array, 1, "Java");
    Array.set(array, 2, "Reflection");
    // 获取数组元素
    String firstElement = (String) Array.get(array, 0);
    System.out.println(firstElement); // 输出: Hello
    // 获取数组长度
    int length = Array.getLength(array);
    System.out.println(length); // 输出: 5
} catch (Exception e) {
    e.printStackTrace();
}
```

### 泛型反射

```java
import java.lang.reflect.*;
import java.util.List;
import java.util.Map;

class GenericClass<T, K, V> {
    private List<T> list;
    private Map<K, V> map;
    
    public void setList(List<T> list) {
        this.list = list;
    }
    
    public Map<K, V> getMap() {
        return map;
    }
}

// 获取泛型信息
try {
    // 获取字段的泛型类型
    Field field = GenericClass.class.getDeclaredField("list");
    field.setAccessible(true);
    
    // 获取泛型类型
    if (field.getGenericType() instanceof ParameterizedType) {
        ParameterizedType pt = (ParameterizedType) field.getGenericType();
        Type[] typeArguments = pt.getActualTypeArguments();
        System.out.println(typeArguments[0]); // 输出: T
    }
    
    // 获取方法的泛型类型
    Method method = GenericClass.class.getMethod("getMap");
    Type returnType = method.getGenericReturnType();
    
    if (returnType instanceof ParameterizedType) {
        ParameterizedType pt = (ParameterizedType) returnType;
        Type[] typeArguments = pt.getActualTypeArguments();
        System.out.println(typeArguments[0]); // 输出: K
        System.out.println(typeArguments[1]); // 输出: V
    }
} catch (Exception e) {
    e.printStackTrace();
}
```

## 常见面试问题

1. **反射机制的作用是什么？**
   - 在运行时获取类的信息（如构造方法、字段、方法等）
   - 在运行时创建类的实例
   - 在运行时调用类的方法和访问/修改字段
   - 实现动态代理、插件系统等功能

2. **反射的优缺点是什么？**
   - 优点：灵活性高，可实现动态加载类、动态调用方法等功能
   - 缺点：性能较低，破坏封装性，增加代码复杂度

3. **如何通过反射创建对象？**
   - 使用Class.newInstance()方法（Java 9后已弃用）
   - 使用Constructor.newInstance()方法（推荐）

4. **如何访问私有成员？**
   - 使用setAccessible(true)方法设置字段、方法或构造函数为可访问

5. **什么是类型擦除？反射如何处理泛型？**
   - 类型擦除：Java泛型在编译时会擦除具体类型，运行时只保留原始类型
   - 反射可以通过ParameterizedType获取泛型的实际类型参数

## 最佳实践

1. **性能优化**：缓存反射结果（如Method、Field对象）以提高性能
2. **安全性**：谨慎使用setAccessible(true)，避免破坏封装性
3. **异常处理**：完善处理反射可能抛出的各种异常
4. **避免过度使用**：反射性能较差，非必要情况下应避免使用
5. **使用替代方案**：考虑使用动态代理、工厂模式等替代方案

## 快速入门提示

- 反射主要用于框架开发、插件系统、动态加载等场景
- 在普通业务代码中应尽量避免使用反射
- 使用反射时，注意处理各种可能的异常
- 对于频繁调用的反射操作，应缓存Method、Field等对象以提高性能