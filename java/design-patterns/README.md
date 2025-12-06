# Java设计模式知识点

## 核心概念速查

### 1. 设计模式概述
- **定义**：在软件设计中，针对特定问题的可重用解决方案
- **目的**：
  - 提高代码可维护性
  - 增强代码可读性
  - 促进团队协作
  - 提高开发效率
- **三大类型**：
  - **创建型模式**：处理对象创建机制
  - **结构型模式**：处理类或对象的组合
  - **行为型模式**：处理对象间职责分配和通信

### 2. 设计模式分类

#### 创建型模式
- **单例模式**：确保一个类只有一个实例
- **工厂模式**：创建对象而不暴露创建逻辑
- **抽象工厂模式**：创建一系列相关或依赖对象
- **建造者模式**：构建复杂对象
- **原型模式**：通过复制现有实例创建对象

#### 结构型模式
- **适配器模式**：使不兼容接口能够协同工作
- **桥接模式**：将抽象部分与实现部分分离
- **组合模式**：将对象组合成树形结构
- **装饰器模式**：动态地给对象添加新功能
- **外观模式**：为复杂子系统提供简单接口
- **享元模式**：通过共享减少内存使用
- **代理模式**：为其他对象提供代理或占位符

#### 行为型模式
- **责任链模式**：将请求沿着处理者链传递
- **命令模式**：将请求封装为对象
- **解释器模式**：定义语言的文法表示
- **迭代器模式**：顺序访问集合对象元素
- **中介者模式**：定义对象间通信方式
- **备忘录模式**：在不破坏封装性的前提下捕获对象状态
- **观察者模式**：定义对象间一对多依赖关系
- **状态模式**：允许对象在内部状态改变时改变行为
- **策略模式**：定义算法族并使它们可互换
- **模板方法模式**：定义算法骨架，子类可重定义某些步骤
- **访问者模式**：在不修改元素类的前提下定义作用于元素的新操作

### 3. Java特性与设计模式

#### 注解与设计模式
```java
// 自定义注解实现策略模式
import java.lang.annotation.*;
import java.lang.reflect.Method;

// 策略注解
@Retention(RetentionPolicy.RUNTIME)
@Target(ElementType.TYPE)
@interface PaymentStrategy {
    String value();
}

// 支付策略接口
interface PaymentProcessor {
    boolean process(double amount);
}

// 具体策略实现
@PaymentStrategy("credit")
class CreditCardProcessor implements PaymentProcessor {
    @Override
    public boolean process(double amount) {
        System.out.println("Processing credit card payment: $" + amount);
        return true;
    }
}

@PaymentStrategy("paypal")
class PayPalProcessor implements PaymentProcessor {
    @Override
    public boolean process(double amount) {
        System.out.println("Processing PayPal payment: $" + amount);
        return true;
    }
}

@PaymentStrategy("bitcoin")
class BitcoinProcessor implements PaymentProcessor {
    @Override
    public boolean process(double amount) {
        System.out.println("Processing Bitcoin payment: $" + amount);
        return true;
    }
}

// 策略工厂
class PaymentProcessorFactory {
    private static final Map<String, PaymentProcessor> processors = new HashMap<>();
    
    static {
        // 扫描并注册所有策略实现
        registerProcessor(CreditCardProcessor.class);
        registerProcessor(PayPalProcessor.class);
        registerProcessor(BitcoinProcessor.class);
    }
    
    private static void registerProcessor(Class<? extends PaymentProcessor> clazz) {
        PaymentStrategy annotation = clazz.getAnnotation(PaymentStrategy.class);
        if (annotation != null) {
            try {
                processors.put(annotation.value(), clazz.newInstance());
            } catch (InstantiationException | IllegalAccessException e) {
                e.printStackTrace();
            }
        }
    }
    
    public static PaymentProcessor getProcessor(String type) {
        return processors.get(type);
    }
}

// 使用示例
public class StrategyPatternDemo {
    public static void main(String[] args) {
        PaymentProcessor processor = PaymentProcessorFactory.getProcessor("credit");
        if (processor != null) {
            processor.process(100.0);
        }
    }
}
```

#### 泛型与设计模式
```java
// 使用泛型实现类型安全的工厂模式
import java.util.*;
import java.util.concurrent.*;

// 泛型产品接口
interface Product<T> {
    T getId();
    void setId(T id);
}

// 具体产品实现
class User implements Product<Long> {
    private Long id;
    private String name;
    
    @Override
    public Long getId() {
        return id;
    }
    
    @Override
    public void setId(Long id) {
        this.id = id;
    }
    
    public String getName() {
        return name;
    }
    
    public void setName(String name) {
        this.name = name;
    }
}

class Order implements Product<String> {
    private String id;
    private double amount;
    
    @Override
    public String getId() {
        return id;
    }
    
    @Override
    public void setId(String id) {
        this.id = id;
    }
    
    public double getAmount() {
        return amount;
    }
    
    public void setAmount(double amount) {
        this.amount = amount;
    }
}

// 泛型工厂接口
interface Factory<T extends Product<ID>, ID> {
    T create(ID id);
}

// 具体工厂实现
class UserFactory implements Factory<User, Long> {
    @Override
    public User create(Long id) {
        User user = new User();
        user.setId(id);
        user.setName("User-" + id);
        return user;
    }
}

class OrderFactory implements Factory<Order, String> {
    @Override
    public Order create(String id) {
        Order order = new Order();
        order.setId(id);
        order.setAmount(100.0);
        return order;
    }
}

// 泛型工厂管理器
class GenericFactoryManager {
    private static final Map<Class<?>, Factory<?, ?>> factories = new ConcurrentHashMap<>();
    
    static {
        registerFactory(User.class, new UserFactory());
        registerFactory(Order.class, new OrderFactory());
    }
    
    public static <T extends Product<ID>, ID> void registerFactory(
            Class<T> productClass, Factory<T, ID> factory) {
        factories.put(productClass, factory);
    }
    
    @SuppressWarnings("unchecked")
    public static <T extends Product<ID>, ID> T createProduct(
            Class<T> productClass, ID id) {
        Factory<T, ID> factory = (Factory<T, ID>) factories.get(productClass);
        if (factory != null) {
            return factory.create(id);
        }
        throw new IllegalArgumentException("No factory registered for " + productClass);
    }
}

// 使用示例
public class GenericFactoryDemo {
    public static void main(String[] args) {
        User user = GenericFactoryManager.createProduct(User.class, 1L);
        System.out.println("User ID: " + user.getId() + ", Name: " + user.getName());
        
        Order order = GenericFactoryManager.createProduct(Order.class, "ORD-001");
        System.out.println("Order ID: " + order.getId() + ", Amount: $" + order.getAmount());
    }
}
```

## 常见面试问题

### 1. 单例模式的几种实现方式及其线程安全性？
答：单例模式确保一个类只有一个实例，并提供全局访问点：

```java
// 1. 饿汉式（线程安全）
class EagerSingleton {
    // 在类加载时就创建实例
    private static final EagerSingleton INSTANCE = new EagerSingleton();
    
    private EagerSingleton() {
        // 私有构造函数
    }
    
    public static EagerSingleton getInstance() {
        return INSTANCE;
    }
}

// 2. 懒汉式（线程不安全）
class LazySingleton {
    private static LazySingleton instance;
    
    private LazySingleton() {
        // 私有构造函数
    }
    
    public static LazySingleton getInstance() {
        if (instance == null) {
            instance = new LazySingleton();
        }
        return instance;
    }
}

// 3. 线程安全的懒汉式（同步方法）
class ThreadSafeLazySingleton {
    private static ThreadSafeLazySingleton instance;
    
    private ThreadSafeLazySingleton() {
        // 私有构造函数
    }
    
    public static synchronized ThreadSafeLazySingleton getInstance() {
        if (instance == null) {
            instance = new ThreadSafeLazySingleton();
        }
        return instance;
    }
}

// 4. 双重检查锁定（推荐）
class DoubleCheckedLockingSingleton {
    // volatile确保多线程环境下的可见性
    private static volatile DoubleCheckedLockingSingleton instance;
    
    private DoubleCheckedLockingSingleton() {
        // 私有构造函数
    }
    
    public static DoubleCheckedLockingSingleton getInstance() {
        // 第一次检查
        if (instance == null) {
            synchronized (DoubleCheckedLockingSingleton.class) {
                // 第二次检查
                if (instance == null) {
                    instance = new DoubleCheckedLockingSingleton();
                }
            }
        }
        return instance;
    }
}

// 5. 静态内部类（推荐）
class StaticInnerClassSingleton {
    private StaticInnerClassSingleton() {
        // 私有构造函数
    }
    
    // 静态内部类在被引用时才会加载
    private static class SingletonHolder {
        private static final StaticInnerClassSingleton INSTANCE = new StaticInnerClassSingleton();
    }
    
    public static StaticInnerClassSingleton getInstance() {
        return SingletonHolder.INSTANCE;
    }
}

// 6. 枚举实现（最安全）
enum EnumSingleton {
    INSTANCE;
    
    public void doSomething() {
        System.out.println("Doing something...");
    }
}

// 使用示例
public class SingletonDemo {
    public static void main(String[] args) {
        // 饿汉式
        EagerSingleton eager1 = EagerSingleton.getInstance();
        EagerSingleton eager2 = EagerSingleton.getInstance();
        System.out.println("Eager Singleton same instance: " + (eager1 == eager2));
        
        // 静态内部类
        StaticInnerClassSingleton static1 = StaticInnerClassSingleton.getInstance();
        StaticInnerClassSingleton static2 = StaticInnerClassSingleton.getInstance();
        System.out.println("Static Inner Class Singleton same instance: " + (static1 == static2));
        
        // 枚举
        EnumSingleton enum1 = EnumSingleton.INSTANCE;
        EnumSingleton enum2 = EnumSingleton.INSTANCE;
        System.out.println("Enum Singleton same instance: " + (enum1 == enum2));
        enum1.doSomething();
    }
}
```

### 2. 工厂模式和抽象工厂模式有什么区别？
答：工厂模式和抽象工厂模式都是创建型模式，但用途不同：

```java
// 简单工厂模式
abstract class Animal {
    public abstract void speak();
}

class Dog extends Animal {
    @Override
    public void speak() {
        System.out.println("Woof!");
    }
}

class Cat extends Animal {
    @Override
    public void speak() {
        System.out.println("Meow!");
    }
}

class AnimalFactory {
    public static Animal createAnimal(String animalType) {
        switch (animalType.toLowerCase()) {
            case "dog":
                return new Dog();
            case "cat":
                return new Cat();
            default:
                throw new IllegalArgumentException("Unknown animal type: " + animalType);
        }
    }
}

// 工厂方法模式
interface AnimalFactoryMethod {
    Animal createAnimal();
}

class DogFactory implements AnimalFactoryMethod {
    @Override
    public Animal createAnimal() {
        return new Dog();
    }
}

class CatFactory implements AnimalFactoryMethod {
    @Override
    public Animal createAnimal() {
        return new Cat();
    }
}

// 抽象工厂模式
// 抽象产品
abstract class AnimalAbstract {
    public abstract void speak();
}

abstract class Food {
    public abstract void prepare();
}

// 具体产品
class DogAnimal extends AnimalAbstract {
    @Override
    public void speak() {
        System.out.println("Woof!");
    }
}

class DogFood extends Food {
    @Override
    public void prepare() {
        System.out.println("Preparing dog food");
    }
}

class CatAnimal extends AnimalAbstract {
    @Override
    public void speak() {
        System.out.println("Meow!");
    }
}

class CatFood extends Food {
    @Override
    public void prepare() {
        System.out.println("Preparing cat food");
    }
}

// 抽象工厂
interface AbstractPetFactory {
    AnimalAbstract createAnimal();
    Food createFood();
}

// 具体工厂
class DogFactoryAbstract implements AbstractPetFactory {
    @Override
    public AnimalAbstract createAnimal() {
        return new DogAnimal();
    }
    
    @Override
    public Food createFood() {
        return new DogFood();
    }
}

class CatFactoryAbstract implements AbstractPetFactory {
    @Override
    public AnimalAbstract createAnimal() {
        return new CatAnimal();
    }
    
    @Override
    public Food createFood() {
        return new CatFood();
    }
}

// 使用示例
public class FactoryPatternDemo {
    public static void main(String[] args) {
        // 简单工厂
        Animal dog = AnimalFactory.createAnimal("dog");
        dog.speak();
        
        // 工厂方法
        AnimalFactoryMethod factory = new DogFactory();
        Animal animal = factory.createAnimal();
        animal.speak();
        
        // 抽象工厂
        AbstractPetFactory petFactory = new DogFactoryAbstract();
        AnimalAbstract pet = petFactory.createAnimal();
        Food food = petFactory.createFood();
        pet.speak();
        food.prepare();
    }
}
```

### 3. 装饰器模式与继承有什么区别？
答：装饰器模式和继承都可以扩展对象功能，但方式和效果不同：

```java
// 继承方式扩展功能
abstract class Beverage {
    String description = "Unknown Beverage";
    
    public String getDescription() {
        return description;
    }
    
    public abstract double cost();
}

class Espresso extends Beverage {
    public Espresso() {
        description = "Espresso";
    }
    
    @Override
    public double cost() {
        return 1.99;
    }
}

// 为添加调料创建子类（继承方式）
class EspressoWithMilk extends Espresso {
    @Override
    public String getDescription() {
        return super.getDescription() + ", Milk";
    }
    
    @Override
    public double cost() {
        return super.cost() + 0.10;
    }
}

class EspressoWithMocha extends Espresso {
    @Override
    public String getDescription() {
        return super.getDescription() + ", Mocha";
    }
    
    @Override
    public double cost() {
        return super.cost() + 0.20;
    }
}

// 装饰器模式实现
interface BeverageDecorator {
    String getDescription();
    double cost();
}

// 具体组件
class SimpleEspresso implements BeverageDecorator {
    @Override
    public String getDescription() {
        return "Espresso";
    }
    
    @Override
    public double cost() {
        return 1.99;
    }
}

// 装饰器基类
abstract class CondimentDecorator implements BeverageDecorator {
    protected BeverageDecorator beverage;
    
    public CondimentDecorator(BeverageDecorator beverage) {
        this.beverage = beverage;
    }
    
    @Override
    public abstract String getDescription();
}

// 具体装饰器
class Milk extends CondimentDecorator {
    public Milk(BeverageDecorator beverage) {
        super(beverage);
    }
    
    @Override
    public String getDescription() {
        return beverage.getDescription() + ", Milk";
    }
    
    @Override
    public double cost() {
        return beverage.cost() + 0.10;
    }
}

class Mocha extends CondimentDecorator {
    public Mocha(BeverageDecorator beverage) {
        super(beverage);
    }
    
    @Override
    public String getDescription() {
        return beverage.getDescription() + ", Mocha";
    }
    
    @Override
    public double cost() {
        return beverage.cost() + 0.20;
    }
}

class Whip extends CondimentDecorator {
    public Whip(BeverageDecorator beverage) {
        super(beverage);
    }
    
    @Override
    public String getDescription() {
        return beverage.getDescription() + ", Whip";
    }
    
    @Override
    public double cost() {
        return beverage.cost() + 0.15;
    }
}

// 使用示例
public class DecoratorPatternDemo {
    public static void main(String[] args) {
        // 继承方式 - 固定组合
        Beverage espressoWithMilk = new EspressoWithMilk();
        System.out.println(espressoWithMilk.getDescription() + " $" + espressoWithMilk.cost());
        
        // 装饰器模式 - 动态组合
        BeverageDecorator beverage = new SimpleEspresso();
        beverage = new Milk(beverage);
        beverage = new Mocha(beverage);
        beverage = new Whip(beverage);
        
        System.out.println(beverage.getDescription() + " $" + beverage.cost());
        
        // 可以很容易地创建不同的组合
        BeverageDecorator anotherBeverage = new SimpleEspresso();
        anotherBeverage = new Mocha(anotherBeverage);
        anotherBeverage = new Mocha(anotherBeverage); // 双倍摩卡
        
        System.out.println(anotherBeverage.getDescription() + " $" + anotherBeverage.cost());
    }
}
```

### 4. 观察者模式在Java中的实现？
答：观察者模式定义了对象间的一对多依赖关系，当一个对象状态改变时，所有依赖它的对象都会得到通知：

```java
import java.util.*;

// 传统观察者模式实现
// 观察者接口
interface Observer {
    void update(float temperature, float humidity, float pressure);
}

// 主题接口
interface Subject {
    void registerObserver(Observer o);
    void removeObserver(Observer o);
    void notifyObservers();
}

// 具体主题
class WeatherData implements Subject {
    private List<Observer> observers;
    private float temperature;
    private float humidity;
    private float pressure;
    
    public WeatherData() {
        observers = new ArrayList<>();
    }
    
    @Override
    public void registerObserver(Observer o) {
        observers.add(o);
    }
    
    @Override
    public void removeObserver(Observer o) {
        observers.remove(o);
    }
    
    @Override
    public void notifyObservers() {
        for (Observer observer : observers) {
            observer.update(temperature, humidity, pressure);
        }
    }
    
    public void measurementsChanged() {
        notifyObservers();
    }
    
    public void setMeasurements(float temperature, float humidity, float pressure) {
        this.temperature = temperature;
        this.humidity = humidity;
        this.pressure = pressure;
        measurementsChanged();
    }
    
    // Getter methods
    public float getTemperature() { return temperature; }
    public float getHumidity() { return humidity; }
    public float getPressure() { return pressure; }
}

// 具体观察者
class CurrentConditionsDisplay implements Observer {
    private float temperature;
    private float humidity;
    private Subject weatherData;
    
    public CurrentConditionsDisplay(Subject weatherData) {
        this.weatherData = weatherData;
        weatherData.registerObserver(this);
    }
    
    @Override
    public void update(float temperature, float humidity, float pressure) {
        this.temperature = temperature;
        this.humidity = humidity;
        display();
    }
    
    public void display() {
        System.out.println("Current conditions: " + temperature + "F degrees and " + humidity + "% humidity");
    }
}

class StatisticsDisplay implements Observer {
    private float maxTemp = 0.0f;
    private float minTemp = 200;
    private float tempSum = 0.0f;
    private int numReadings;
    private Subject weatherData;
    
    public StatisticsDisplay(Subject weatherData) {
        this.weatherData = weatherData;
        weatherData.registerObserver(this);
    }
    
    @Override
    public void update(float temperature, float humidity, float pressure) {
        tempSum += temperature;
        numReadings++;
        
        if (temperature > maxTemp) {
            maxTemp = temperature;
        }
        
        if (temperature < minTemp) {
            minTemp = temperature;
        }
        
        display();
    }
    
    public void display() {
        System.out.println("Avg/Max/Min temperature = " + (tempSum / numReadings) 
            + "/" + maxTemp + "/" + minTemp);
    }
}

// 使用Java内置观察者模式
import java.beans.PropertyChangeListener;
import java.beans.PropertyChangeSupport;

class ModernWeatherData {
    private PropertyChangeSupport support;
    private float temperature;
    private float humidity;
    private float pressure;
    
    public ModernWeatherData() {
        support = new PropertyChangeSupport(this);
    }
    
    public void addPropertyChangeListener(PropertyChangeListener pcl) {
        support.addPropertyChangeListener(pcl);
    }
    
    public void removePropertyChangeListener(PropertyChangeListener pcl) {
        support.removePropertyChangeListener(pcl);
    }
    
    public void setMeasurements(float temperature, float humidity, float pressure) {
        // 触发属性变化事件
        support.firePropertyChange("measurements", null, 
            new float[]{temperature, humidity, pressure});
    }
}

class ModernDisplay implements PropertyChangeListener {
    private String name;
    
    public ModernDisplay(String name) {
        this.name = name;
    }
    
    @Override
    public void propertyChange(java.beans.PropertyChangeEvent evt) {
        if ("measurements".equals(evt.getPropertyName())) {
            float[] measurements = (float[]) evt.getNewValue();
            System.out.println(name + " received: Temperature=" + measurements[0] + 
                "F, Humidity=" + measurements[1] + "%, Pressure=" + measurements[2]);
        }
    }
}

// 使用示例
public class ObserverPatternDemo {
    public static void main(String[] args) {
        // 传统观察者模式
        WeatherData weatherData = new WeatherData();
        
        CurrentConditionsDisplay currentDisplay = new CurrentConditionsDisplay(weatherData);
        StatisticsDisplay statisticsDisplay = new StatisticsDisplay(weatherData);
        
        System.out.println("Setting measurements to 80, 65, 30.4");
        weatherData.setMeasurements(80, 65, 30.4f);
        
        System.out.println("\nSetting measurements to 82, 70, 29.2");
        weatherData.setMeasurements(82, 70, 29.2f);
        
        System.out.println("\nSetting measurements to 78, 90, 29.2");
        weatherData.setMeasurements(78, 90, 29.2f);
        
        System.out.println("\n--- Using Java Built-in Observer Pattern ---");
        
        // Java内置观察者模式
        ModernWeatherData modernWeatherData = new ModernWeatherData();
        
        ModernDisplay display1 = new ModernDisplay("Display 1");
        ModernDisplay display2 = new ModernDisplay("Display 2");
        
        modernWeatherData.addPropertyChangeListener(display1);
        modernWeatherData.addPropertyChangeListener(display2);
        
        modernWeatherData.setMeasurements(85, 70, 30.0f);
    }
}
```

### 5. 策略模式如何提高代码灵活性？
答：策略模式定义了一系列算法，把它们一个个封装起来，并且使它们可以互相替换：

```java
// 传统策略模式实现
// 策略接口
interface SortStrategy {
    void sort(int[] array);
}

// 具体策略实现
class BubbleSort implements SortStrategy {
    @Override
    public void sort(int[] array) {
        System.out.println("Sorting using Bubble Sort");
        int n = array.length;
        for (int i = 0; i < n - 1; i++) {
            for (int j = 0; j < n - i - 1; j++) {
                if (array[j] > array[j + 1]) {
                    // swap temp and array[i]
                    int temp = array[j];
                    array[j] = array[j + 1];
                    array[j + 1] = temp;
                }
            }
        }
    }
}

class QuickSort implements SortStrategy {
    @Override
    public void sort(int[] array) {
        System.out.println("Sorting using Quick Sort");
        quickSort(array, 0, array.length - 1);
    }
    
    private void quickSort(int[] array, int low, int high) {
        if (low < high) {
            int pi = partition(array, low, high);
            quickSort(array, low, pi - 1);
            quickSort(array, pi + 1, high);
        }
    }
    
    private int partition(int[] array, int low, int high) {
        int pivot = array[high];
        int i = (low - 1);
        
        for (int j = low; j < high; j++) {
            if (array[j] <= pivot) {
                i++;
                int temp = array[i];
                array[i] = array[j];
                array[j] = temp;
            }
        }
        
        int temp = array[i + 1];
        array[i + 1] = array[high];
        array[high] = temp;
        
        return i + 1;
    }
}

class MergeSort implements SortStrategy {
    @Override
    public void sort(int[] array) {
        System.out.println("Sorting using Merge Sort");
        mergeSort(array, 0, array.length - 1);
    }
    
    private void mergeSort(int[] array, int left, int right) {
        if (left < right) {
            int middle = (left + right) / 2;
            
            mergeSort(array, left, middle);
            mergeSort(array, middle + 1, right);
            
            merge(array, left, middle, right);
        }
    }
    
    private void merge(int[] array, int left, int middle, int right) {
        int n1 = middle - left + 1;
        int n2 = right - middle;
        
        int[] leftArray = new int[n1];
        int[] rightArray = new int[n2];
        
        for (int i = 0; i < n1; ++i)
            leftArray[i] = array[left + i];
        for (int j = 0; j < n2; ++j)
            rightArray[j] = array[middle + 1 + j];
        
        int i = 0, j = 0;
        int k = left;
        
        while (i < n1 && j < n2) {
            if (leftArray[i] <= rightArray[j]) {
                array[k] = leftArray[i];
                i++;
            } else {
                array[k] = rightArray[j];
                j++;
            }
            k++;
        }
        
        while (i < n1) {
            array[k] = leftArray[i];
            i++;
            k++;
        }
        
        while (j < n2) {
            array[k] = rightArray[j];
            j++;
            k++;
        }
    }
}

// 上下文类
class SortContext {
    private SortStrategy strategy;
    
    public SortContext(SortStrategy strategy) {
        this.strategy = strategy;
    }
    
    public void setStrategy(SortStrategy strategy) {
        this.strategy = strategy;
    }
    
    public void executeSort(int[] array) {
        strategy.sort(array);
    }
}

// 使用Java 8函数式接口的策略模式
import java.util.Arrays;
import java.util.Comparator;
import java.util.function.Function;

@FunctionalInterface
interface SortingAlgorithm {
    int[] sort(int[] array);
}

class FunctionalSorter {
    private SortingAlgorithm algorithm;
    
    public FunctionalSorter(SortingAlgorithm algorithm) {
        this.algorithm = algorithm;
    }
    
    public int[] sort(int[] array) {
        return algorithm.sort(array);
    }
    
    public void setAlgorithm(SortingAlgorithm algorithm) {
        this.algorithm = algorithm;
    }
}

// 使用示例
public class StrategyPatternDemo {
    public static void main(String[] args) {
        int[] array1 = {64, 34, 25, 12, 22, 11, 90};
        int[] array2 = {64, 34, 25, 12, 22, 11, 90};
        int[] array3 = {64, 34, 25, 12, 22, 11, 90};
        
        System.out.println("Original Array: " + Arrays.toString(array1));
        
        // 传统策略模式
        SortContext context = new SortContext(new BubbleSort());
        context.executeSort(array1);
        System.out.println("Bubble Sorted: " + Arrays.toString(array1));
        
        context.setStrategy(new QuickSort());
        context.executeSort(array2);
        System.out.println("Quick Sorted: " + Arrays.toString(array2));
        
        context.setStrategy(new MergeSort());
        context.executeSort(array3);
        System.out.println("Merge Sorted: " + Arrays.toString(array3));
        
        System.out.println("\n--- Using Functional Approach ---");
        
        // 函数式策略模式
        FunctionalSorter sorter = new FunctionalSorter(arr -> {
            System.out.println("Sorting using Java 8 Streams");
            return Arrays.stream(arr)
                         .sorted()
                         .toArray();
        });
        
        int[] array4 = {64, 34, 25, 12, 22, 11, 90};
        int[] sortedArray = sorter.sort(array4);
        System.out.println("Stream Sorted: " + Arrays.toString(sortedArray));
    }
}
```

## 最佳实践

### 1. 选择合适的设计模式
```java
// 何时使用单例模式
class DatabaseConnectionManager {
    private static volatile DatabaseConnectionManager instance;
    private Map<String, Connection> connections;
    
    private DatabaseConnectionManager() {
        connections = new HashMap<>();
    }
    
    public static DatabaseConnectionManager getInstance() {
        if (instance == null) {
            synchronized (DatabaseConnectionManager.class) {
                if (instance == null) {
                    instance = new DatabaseConnectionManager();
                }
            }
        }
        return instance;
    }
    
    public Connection getConnection(String dbName) {
        return connections.computeIfAbsent(dbName, this::createConnection);
    }
    
    private Connection createConnection(String dbName) {
        // 实际的数据库连接创建逻辑
        System.out.println("Creating connection to " + dbName);
        return new MockConnection(); // 模拟连接
    }
}

// 模拟连接类
class MockConnection {
    // 模拟数据库连接
}

// 何时使用工厂模式
enum PaymentType {
    CREDIT_CARD, PAYPAL, BITCOIN
}

interface PaymentProcessor {
    boolean process(double amount);
}

class CreditCardProcessor implements PaymentProcessor {
    @Override
    public boolean process(double amount) {
        System.out.println("Processing credit card payment: $" + amount);
        return true;
    }
}

class PayPalProcessor implements PaymentProcessor {
    @Override
    public boolean process(double amount) {
        System.out.println("Processing PayPal payment: $" + amount);
        return true;
    }
}

class BitcoinProcessor implements PaymentProcessor {
    @Override
    public boolean process(double amount) {
        System.out.println("Processing Bitcoin payment: $" + amount);
        return true;
    }
}

class PaymentProcessorFactory {
    public static PaymentProcessor createProcessor(PaymentType type) {
        switch (type) {
            case CREDIT_CARD:
                return new CreditCardProcessor();
            case PAYPAL:
                return new PayPalProcessor();
            case BITCOIN:
                return new BitcoinProcessor();
            default:
                throw new IllegalArgumentException("Unsupported payment type: " + type);
        }
    }
}

// 何时使用观察者模式
import java.util.concurrent.CopyOnWriteArrayList;

class EventManager {
    private Map<String, List<EventListener>> listeners = new HashMap<>();
    
    public void subscribe(String eventType, EventListener listener) {
        listeners.computeIfAbsent(eventType, k -> new CopyOnWriteArrayList<>()).add(listener);
    }
    
    public void unsubscribe(String eventType, EventListener listener) {
        if (listeners.containsKey(eventType)) {
            listeners.get(eventType).remove(listener);
        }
    }
    
    public void notify(String eventType, Event event) {
        if (listeners.containsKey(eventType)) {
            for (EventListener listener : listeners.get(eventType)) {
                listener.update(event);
            }
        }
    }
}

interface EventListener {
    void update(Event event);
}

class Event {
    private String type;
    private Object data;
    
    public Event(String type, Object data) {
        this.type = type;
        this.data = data;
    }
    
    // Getters
    public String getType() { return type; }
    public Object getData() { return data; }
}

// 何时使用策略模式
interface CompressionStrategy {
    byte[] compress(byte[] data);
}

class ZipCompression implements CompressionStrategy {
    @Override
    public byte[] compress(byte[] data) {
        System.out.println("Compressing using ZIP");
        // 模拟压缩
        return data;
    }
}

class RarCompression implements CompressionStrategy {
    @Override
    public byte[] compress(byte[] data) {
        System.out.println("Compressing using RAR");
        // 模拟压缩
        return data;
    }
}

class SevenZipCompression implements CompressionStrategy {
    @Override
    public byte[] compress(byte[] data) {
        System.out.println("Compressing using 7-Zip");
        // 模拟压缩
        return data;
    }
}

class FileCompressor {
    private CompressionStrategy strategy;
    
    public FileCompressor(CompressionStrategy strategy) {
        this.strategy = strategy;
    }
    
    public byte[] compress(byte[] data) {
        return strategy.compress(data);
    }
    
    public void setStrategy(CompressionStrategy strategy) {
        this.strategy = strategy;
    }
}
```

### 2. 避免过度设计
```java
// 不好的做法：过度使用设计模式
class OverEngineeredUserManager {
    private static volatile OverEngineeredUserManager instance;
    private UserFactory factory;
    private ValidationStrategy validationStrategy;
    private LoggingDecorator logger;
    
    private OverEngineeredUserManager() {
        this.factory = new UserFactory();
        this.validationStrategy = new EmailValidationStrategy();
        this.logger = new LoggingDecorator(new FileLogger());
    }
    
    public static OverEngineeredUserManager getInstance() {
        if (instance == null) {
            synchronized (OverEngineeredUserManager.class) {
                if (instance == null) {
                    instance = new OverEngineeredUserManager();
                }
            }
        }
        return instance;
    }
    
    // 过度复杂的方法
}

// 好的做法：简单直接
class SimpleUserManager {
    private List<User> users;
    
    public SimpleUserManager() {
        this.users = new ArrayList<>();
    }
    
    public void addUser(User user) {
        if (isValidEmail(user.getEmail())) {
            users.add(user);
            log("Added user: " + user.getName());
        } else {
            throw new IllegalArgumentException("Invalid email");
        }
    }
    
    private boolean isValidEmail(String email) {
        return email != null && email.contains("@");
    }
    
    private void log(String message) {
        System.out.println("[LOG] " + message);
    }
}

class User {
    private String name;
    private String email;
    
    public User(String name, String email) {
        this.name = name;
        this.email = email;
    }
    
    // Getters
    public String getName() { return name; }
    public String getEmail() { return email; }
}

// 什么时候不应该使用设计模式
/*
1. 简单问题不需要复杂解决方案
2. 过早优化
3. 团队不熟悉的设计模式
4. 性能敏感的场景
5. 一次性代码
*/

// 重构示例：简化过度设计
// 重构前（复杂）
class ComplexNotificationService {
    private NotificationFactory factory;
    private DeliveryStrategy strategy;
    private NotificationObserver observer;
    
    public ComplexNotificationService() {
        this.factory = new NotificationFactory();
        this.strategy = new DeliveryStrategy();
        this.observer = new NotificationObserver();
    }
    
    public void sendNotification(String message, Recipient recipient) {
        Notifier notifier = factory.createNotifier(recipient.getType());
        DeliveryPlan plan = strategy.planDelivery(message, recipient);
        Result result = notifier.notify(plan);
        observer.notifySent(message, recipient, result);
    }
}

// 重构后（简化）
class SimpleNotificationService {
    public void sendNotification(String message, Recipient recipient) {
        switch (recipient.getType()) {
            case "email":
                sendEmail(message, recipient);
                break;
            case "sms":
                sendSMS(message, recipient);
                break;
            default:
                throw new IllegalArgumentException("Unsupported recipient type: " + recipient.getType());
        }
    }
    
    private void sendEmail(String message, Recipient recipient) {
        System.out.println("Sending email to " + recipient.getAddress() + ": " + message);
    }
    
    private void sendSMS(String message, Recipient recipient) {
        System.out.println("Sending SMS to " + recipient.getPhone() + ": " + message);
    }
}

class Recipient {
    private String type;
    private String address;
    private String phone;
    
    public Recipient(String type, String address, String phone) {
        this.type = type;
        this.address = address;
        this.phone = phone;
    }
    
    // Getters
    public String getType() { return type; }
    public String getAddress() { return address; }
    public String getPhone() { return phone; }
}
```

### 3. 结合Java特性的设计模式实现
```java
// 使用Lambda表达式和函数式接口
import java.util.function.*;
import java.util.stream.*;

@FunctionalInterface
interface Validator<T> {
    boolean validate(T value);
}

class ValidationUtils {
    public static <T> boolean validate(T value, Validator<T> validator) {
        return validator.validate(value);
    }
    
    public static <T> Validator<T> and(Validator<T>... validators) {
        return value -> Arrays.stream(validators)
                             .allMatch(validator -> validator.validate(value));
    }
    
    public static <T> Validator<T> or(Validator<T>... validators) {
        return value -> Arrays.stream(validators)
                             .anyMatch(validator -> validator.validate(value));
    }
}

// 使用Optional避免空指针异常
class UserService {
    private Map<Long, User> users = new HashMap<>();
    
    public Optional<User> findUserById(Long id) {
        return Optional.ofNullable(users.get(id));
    }
    
    public String getUserName(Long id) {
        return findUserById(id)
                .map(User::getName)
                .orElse("Unknown User");
    }
    
    public void processUser(Long id, Consumer<User> processor) {
        findUserById(id).ifPresent(processor);
    }
}

// 使用Stream API实现责任链模式
class ProcessingChain {
    private List<Function<String, Optional<String>>> processors;
    
    public ProcessingChain() {
        this.processors = new ArrayList<>();
    }
    
    public ProcessingChain addProcessor(Function<String, Optional<String>> processor) {
        processors.add(processor);
        return this;
    }
    
    public Optional<String> process(String input) {
        return processors.stream()
                        .reduce(
                            (processedInput) -> Optional.of(input),
                            (chain, processor) -> (inp) -> 
                                chain.apply(inp).flatMap(processor::apply),
                            (chain1, chain2) -> chain1
                        )
                        .apply(input);
    }
}

// 使用注解实现策略模式
@Retention(RetentionPolicy.RUNTIME)
@Target(ElementType.TYPE)
@interface CompressionType {
    String value();
}

@CompressionType("zip")
class ZipCompressor {
    public byte[] compress(byte[] data) {
        System.out.println("Compressing with ZIP");
        return data; // 模拟压缩
    }
}

@CompressionType("rar")
class RarCompressor {
    public byte[] compress(byte[] data) {
        System.out.println("Compressing with RAR");
        return data; // 模拟压缩
    }
}

class AnnotationBasedCompressorFactory {
    private static final Map<String, Object> compressors = new HashMap<>();
    
    static {
        registerCompressor(ZipCompressor.class);
        registerCompressor(RarCompressor.class);
    }
    
    private static void registerCompressor(Class<?> clazz) {
        CompressionType annotation = clazz.getAnnotation(CompressionType.class);
        if (annotation != null) {
            try {
                compressors.put(annotation.value(), clazz.newInstance());
            } catch (InstantiationException | IllegalAccessException e) {
                e.printStackTrace();
            }
        }
    }
    
    public static Object getCompressor(String type) {
        return compressors.get(type);
    }
}
```

### 4. 测试友好的设计模式
```java
// 依赖注入提高可测试性
interface EmailService {
    boolean sendEmail(String to, String subject, String body);
}

class SmtpEmailService implements EmailService {
    @Override
    public boolean sendEmail(String to, String subject, String body) {
        System.out.println("Sending email to " + to + ": " + subject);
        return true;
    }
}

class MockEmailService implements EmailService {
    private List<Email> sentEmails = new ArrayList<>();
    
    @Override
    public boolean sendEmail(String to, String subject, String body) {
        sentEmails.add(new Email(to, subject, body));
        return true;
    }
    
    public List<Email> getSentEmails() {
        return new ArrayList<>(sentEmails);
    }
}

class Email {
    private String to;
    private String subject;
    private String body;
    
    public Email(String to, String subject, String body) {
        this.to = to;
        this.subject = subject;
        this.body = body;
    }
    
    // Getters
    public String getTo() { return to; }
    public String getSubject() { return subject; }
    public String getBody() { return body; }
}

class UserServiceWithDI {
    private EmailService emailService;
    
    public UserServiceWithDI(EmailService emailService) {
        this.emailService = emailService;
    }
    
    public boolean registerUser(String email, String name) {
        // 用户注册逻辑
        boolean success = true;
        
        if (success) {
            emailService.sendEmail(email, "Welcome!", "Hello " + name + ", welcome to our platform!");
        }
        
        return success;
    }
}

// 使用工厂模式提高测试性
interface DatabaseFactory {
    UserRepository createUserRepository();
    OrderRepository createOrderRepository();
}

class ProductionDatabaseFactory implements DatabaseFactory {
    @Override
    public UserRepository createUserRepository() {
        return new ProductionUserRepository();
    }
    
    @Override
    public OrderRepository createOrderRepository() {
        return new ProductionOrderRepository();
    }
}

class TestDatabaseFactory implements DatabaseFactory {
    @Override
    public UserRepository createUserRepository() {
        return new MockUserRepository();
    }
    
    @Override
    public OrderRepository createOrderRepository() {
        return new MockOrderRepository();
    }
}

class MockUserRepository implements UserRepository {
    @Override
    public User findById(Long userId) {
        return new User("Test User", "test@example.com");
    }
}

class MockOrderRepository implements OrderRepository {
    @Override
    public List<Order> findByUserId(Long userId) {
        return Arrays.asList(new Order(1L, userId, 100.0));
    }
}

interface UserRepository {
    User findById(Long userId);
}

interface OrderRepository {
    List<Order> findByUserId(Long userId);
}

class OrderService {
    private UserRepository userRepo;
    private OrderRepository orderRepo;
    
    public OrderService(DatabaseFactory factory) {
        this.userRepo = factory.createUserRepository();
        this.orderRepo = factory.createOrderRepository();
    }
    
    public UserOrderInfo getUserOrders(Long userId) {
        User user = userRepo.findById(userId);
        List<Order> orders = orderRepo.findByUserId(userId);
        return new UserOrderInfo(user, orders);
    }
}

class UserOrderInfo {
    private User user;
    private List<Order> orders;
    
    public UserOrderInfo(User user, List<Order> orders) {
        this.user = user;
        this.orders = orders;
    }
    
    // Getters
    public User getUser() { return user; }
    public List<Order> getOrders() { return orders; }
}

class Order {
    private Long id;
    private Long userId;
    private double amount;
    
    public Order(Long id, Long userId, double amount) {
        this.id = id;
        this.userId = userId;
        this.amount = amount;
    }
    
    // Getters
    public Long getId() { return id; }
    public Long getUserId() { return userId; }
    public double getAmount() { return amount; }
}
```

## 快速入门提示

1. **学习路径建议**：
```java
// 第一步：掌握基础模式
// 1. 单例模式 - 理解全局唯一实例的概念
class SimpleSingleton {
    private static volatile SimpleSingleton instance;
    
    private SimpleSingleton() {}
    
    public static SimpleSingleton getInstance() {
        if (instance == null) {
            synchronized (SimpleSingleton.class) {
                if (instance == null) {
                    instance = new SimpleSingleton();
                }
            }
        }
        return instance;
    }
}

// 2. 工厂模式 - 理解对象创建的封装
interface Animal {
    void speak();
}

class Dog implements Animal {
    @Override
    public void speak() {
        System.out.println("Woof!");
    }
}

class Cat implements Animal {
    @Override
    public void speak() {
        System.out.println("Meow!");
    }
}

class AnimalFactory {
    public static Animal createAnimal(String type) {
        switch (type.toLowerCase()) {
            case "dog": return new Dog();
            case "cat": return new Cat();
            default: throw new IllegalArgumentException("Unknown animal: " + type);
        }
    }
}

// 第二步：学习结构型模式
// 1. 装饰器模式 - 理解功能增强
interface Coffee {
    String getDescription();
    double cost();
}

class SimpleCoffee implements Coffee {
    @Override
    public String getDescription() {
        return "Simple coffee";
    }
    
    @Override
    public double cost() {
        return 2.0;
    }
}

abstract class CoffeeDecorator implements Coffee {
    protected Coffee coffee;
    
    public CoffeeDecorator(Coffee coffee) {
        this.coffee = coffee;
    }
}

class MilkDecorator extends CoffeeDecorator {
    public MilkDecorator(Coffee coffee) {
        super(coffee);
    }
    
    @Override
    public String getDescription() {
        return coffee.getDescription() + ", milk";
    }
    
    @Override
    public double cost() {
        return coffee.cost() + 0.5;
    }
}

// 2. 适配器模式 - 理解接口转换
interface MediaPlayer {
    void play(String audioType, String fileName);
}

interface AdvancedMediaPlayer {
    void playVlc(String fileName);
    void playMp4(String fileName);
}

class VlcPlayer implements AdvancedMediaPlayer {
    @Override
    public void playVlc(String fileName) {
        System.out.println("Playing vlc file: " + fileName);
    }
    
    @Override
    public void playMp4(String fileName) {
        // Do nothing
    }
}

class Mp4Player implements AdvancedMediaPlayer {
    @Override
    public void playVlc(String fileName) {
        // Do nothing
    }
    
    @Override
    public void playMp4(String fileName) {
        System.out.println("Playing mp4 file: " + fileName);
    }
}

class MediaAdapter implements MediaPlayer {
    AdvancedMediaPlayer advancedMusicPlayer;
    
    public MediaAdapter(String audioType) {
        if (audioType.equalsIgnoreCase("vlc")) {
            advancedMusicPlayer = new VlcPlayer();
        } else if (audioType.equalsIgnoreCase("mp4")) {
            advancedMusicPlayer = new Mp4Player();
        }
    }
    
    @Override
    public void play(String audioType, String fileName) {
        if (audioType.equalsIgnoreCase("vlc")) {
            advancedMusicPlayer.playVlc(fileName);
        } else if (audioType.equalsIgnoreCase("mp4")) {
            advancedMusicPlayer.playMp4(fileName);
        }
    }
}

// 第三步：掌握行为型模式
// 1. 观察者模式 - 理解事件驱动
interface Observer {
    void update();
}

class Subject {
    private List<Observer> observers = new ArrayList<>();
    
    public void attach(Observer observer) {
        observers.add(observer);
    }
    
    public void notifyAllObservers() {
        for (Observer observer : observers) {
            observer.update();
        }
    }
}

// 2. 策略模式 - 理解算法封装
interface Strategy {
    int doOperation(int num1, int num2);
}

class OperationAdd implements Strategy {
    @Override
    public int doOperation(int num1, int num2) {
        return num1 + num2;
    }
}

class OperationMultiply implements Strategy {
    @Override
    public int doOperation(int num1, int num2) {
        return num1 * num2;
    }
}

class Context {
    private Strategy strategy;
    
    public Context(Strategy strategy) {
        this.strategy = strategy;
    }
    
    public int executeStrategy(int num1, int num2) {
        return strategy.doOperation(num1, num2);
    }
}
```

2. **实践项目推荐**：
   - 实现一个简单的电商系统，运用多种设计模式
   - 构建一个日志系统，使用观察者模式和策略模式
   - 开发一个游戏框架，使用状态模式和命令模式
   - 创建一个数据处理管道，使用责任链模式

3. **避免的常见错误**：
```java
// 错误1：过度使用设计模式
// 不好的做法
class OverEngineeredCalculator {
    private OperationFactory factory;
    private CalculationStrategy strategy;
    private CalculationObserver observer;
    
    // 过度工程化
}

// 好的做法
class SimpleCalculator {
    public int add(int a, int b) {
        return a + b;
    }
    
    public int multiply(int a, int b) {
        return a * b;
    }
}

// 错误2：忽略设计原则
// 不好的做法
class BadDesign {
    public void processEverything() {
        // 一个方法做所有事情
    }
}

// 好的做法
class GoodDesign {
    public void processData() {
        readData();
        validateData();
        saveData();
    }
    
    private void readData() { /* 读取数据 */ }
    private void validateData() { /* 验证数据 */ }
    private void saveData() { /* 保存数据 */ }
}

// 错误3：不考虑测试性
// 不好的做法
class BadService {
    private Database db = new Database(); // 硬编码依赖
}

// 好的做法
class GoodService {
    private Database db;
    
    public GoodService(Database db) { // 依赖注入
        this.db = db;
    }
}
```

4. **推荐学习资源**：
   - 《设计模式：可复用面向对象软件的基础》
   - 《Head First设计模式》
   - Oracle官方Java教程
   - GitHub上的Java设计模式项目
   - 在线课程和教程

5. **代码质量检查清单**：
   - 是否解决了实际问题而不是虚构问题？
   - 是否增加了不必要的复杂性？
   - 是否易于理解和维护？
   - 是否考虑了测试性？
   - 是否充分利用了Java语言特性？
   - 是否符合SOLID原则？