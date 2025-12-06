# Java 异常处理核心概念速查

## 核心概念

### 异常基础

```java
// 异常的基本结构
public class ExceptionDemo {
    public static void main(String[] args) {
        try {
            // 可能抛出异常的代码
            int result = 10 / 0;
        } catch (ArithmeticException e) {
            // 捕获特定异常并处理
            System.out.println("捕获到算术异常: " + e.getMessage());
        } finally {
            // 无论是否发生异常都会执行的代码
            System.out.println("finally块执行");
        }
    }
}
```

### 异常类型层次结构

```
Throwable
├── Error（错误）
│   ├── VirtualMachineError
│   │   ├── OutOfMemoryError
│   │   ├── StackOverflowError
│   ├── AssertionError
│   └── ...
└── Exception（异常）
    ├── RuntimeException（运行时异常）
    │   ├── NullPointerException
    │   ├── ArrayIndexOutOfBoundsException
    │   ├── ClassCastException
    │   ├── IllegalArgumentException
    │   └── ...
    └── CheckedException（受检异常）
        ├── IOException
        │   ├── FileNotFoundException
        │   ├── EOFException
        │   └── ...
        ├── SQLException
        ├── ParseException
        └── ...
```

### try-catch-finally 结构

```java
try {
    // 可能抛出异常的代码块
    System.out.println("执行try块");
    int result = 10 / 0; // 抛出ArithmeticException
} catch (ArithmeticException e) {
    // 捕获特定类型的异常
    System.out.println("捕获到算术异常: " + e.getMessage());
} catch (Exception e) {
    // 捕获其他所有异常
    System.out.println("捕获到其他异常: " + e.getMessage());
} finally {
    // 无论是否发生异常都会执行的代码
    System.out.println("执行finally块");
}
```

### 多重捕获（Java 7+）

```java
try {
    // 可能抛出多种异常的代码
    String str = null;
    System.out.println(str.length()); // 可能抛出NullPointerException
    int[] arr = new int[5];
    arr[10] = 1; // 可能抛出ArrayIndexOutOfBoundsException
} catch (NullPointerException | ArrayIndexOutOfBoundsException e) {
    // 同时捕获多种异常类型
    System.out.println("捕获到空指针或数组越界异常: " + e.getMessage());
    System.out.println("异常类型: " + e.getClass().getSimpleName());
}
```

### 抛出异常

```java
public class ThrowExample {
    public static void validateAge(int age) {
        if (age < 18) {
            // 手动抛出异常
            throw new IllegalArgumentException("年龄必须大于或等于18岁");
        }
        System.out.println("年龄验证通过");
    }
    
    public static void main(String[] args) {
        try {
            validateAge(15);
        } catch (IllegalArgumentException e) {
            System.out.println("捕获到异常: " + e.getMessage());
        }
    }
}
```

### 声明异常 throws

```java
import java.io.IOException;
import java.io.FileReader;

public class ThrowsExample {
    // 方法声明它可能抛出IOException
    public static void readFile(String filePath) throws IOException {
        FileReader reader = new FileReader(filePath);
        int data = reader.read();
        reader.close();
    }
    
    public static void main(String[] args) {
        try {
            readFile("example.txt"); // 调用者必须处理或继续声明异常
        } catch (IOException e) {
            System.out.println("文件读取失败: " + e.getMessage());
        }
    }
}
```

### 自定义异常

```java
// 创建自定义检查型异常
class InsufficientFundsException extends Exception {
    private double amount;
    
    public InsufficientFundsException(double amount) {
        super("余额不足: 需要 " + amount + " 元");
        this.amount = amount;
    }
    
    public double getAmount() {
        return amount;
    }
}

// 创建自定义非检查型异常
class InvalidAccountException extends RuntimeException {
    public InvalidAccountException(String message) {
        super(message);
    }
}

// 使用自定义异常
public class CustomExceptionDemo {
    private double balance;
    
    public void withdraw(double amount) throws InsufficientFundsException {
        if (amount > balance) {
            throw new InsufficientFundsException(amount - balance);
        }
        balance -= amount;
    }
    
    public static void main(String[] args) {
        CustomExceptionDemo account = new CustomExceptionDemo();
        
        try {
            account.withdraw(1000);
        } catch (InsufficientFundsException e) {
            System.out.println("处理自定义异常: " + e.getMessage());
            System.out.println("还差 " + e.getAmount() + " 元");
        }
    }
}
```

### 异常链

```java
public class ExceptionChaining {
    public static void main(String[] args) {
        try {
            performOperation();
        } catch (OperationFailedException e) {
            System.out.println("操作失败: " + e.getMessage());
            System.out.println("根本原因: " + e.getCause().getMessage());
            e.printStackTrace();
        }
    }
    
    public static void performOperation() throws OperationFailedException {
        try {
            // 模拟数据库操作
            connectToDatabase();
        } catch (DatabaseException e) {
            // 将原始异常包装为新异常
            throw new OperationFailedException("操作无法完成", e);
        }
    }
    
    public static void connectToDatabase() throws DatabaseException {
        throw new DatabaseException("无法连接到数据库");
    }
}

class DatabaseException extends Exception {
    public DatabaseException(String message) {
        super(message);
    }
}

class OperationFailedException extends Exception {
    public OperationFailedException(String message, Throwable cause) {
        super(message, cause); // 传递原始异常作为cause
    }
}
```

### try-with-resources（Java 7+）

```java
import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

public class TryWithResourcesDemo {
    public static void main(String[] args) {
        // try-with-resources会自动关闭实现了AutoCloseable接口的资源
        try (BufferedReader reader = new BufferedReader(new FileReader("example.txt"))) {
            String line;
            while ((line = reader.readLine()) != null) {
                System.out.println(line);
            }
        } catch (IOException e) {
            System.out.println("文件处理异常: " + e.getMessage());
        } // reader会在此处自动关闭
    }
}

// 自定义AutoCloseable资源
class CustomResource implements AutoCloseable {
    @Override
    public void close() throws Exception {
        System.out.println("资源被自动关闭");
    }
}
```

### 异常与finally中的返回值

```java
public class FinallyReturnValue {
    public static int testFinally() {
        try {
            return 1;
        } catch (Exception e) {
            return 2;
        } finally {
            // finally中的return会覆盖try或catch中的return值
            System.out.println("执行finally块");
            // return 3; // 取消注释后，返回值将变为3
        }
    }
    
    public static void main(String[] args) {
        int result = testFinally();
        System.out.println("返回值: " + result);
    }
}
```

### assert断言

```java
public class AssertDemo {
    public static void main(String[] args) {
        // 编译时启用断言：javac -source 1.8 AssertDemo.java
        // 运行时启用断言：java -ea AssertDemo
        
        int age = -5;
        
        // 简单断言
        assert age > 0 : "年龄必须为正数";
        
        System.out.println("程序继续执行");
    }
}
```

## 常见面试问题

1. **Java中的异常层次结构是什么？**
   - 所有异常都是Throwable的子类
   - Throwable分为Error和Exception两大类
   - Error表示严重错误，程序一般无法恢复
   - Exception分为RuntimeException（运行时异常）和CheckedException（受检异常）

2. **运行时异常和受检异常的区别是什么？**
   - 运行时异常（RuntimeException及其子类）：不需要在代码中显式处理
   - 受检异常：必须在代码中显式处理（使用try-catch或throws声明）

3. **try-catch-finally块的执行顺序是什么？**
   - 首先执行try块
   - 如果发生异常，执行匹配的catch块
   - 无论是否发生异常，最后都会执行finally块
   - finally块中的return语句会覆盖try或catch中的return值

4. **throw和throws的区别是什么？**
   - throw：用于方法体内，手动抛出一个具体的异常实例
   - throws：用于方法声明上，表示该方法可能抛出的异常类型

5. **什么是异常链？有什么作用？**
   - 异常链是将原始异常包装在新异常中，同时保留原始异常信息的技术
   - 作用：提供更详细的异常上下文信息，便于调试和异常处理

6. **try-with-resources的作用是什么？**
   - 自动关闭实现了AutoCloseable接口的资源
   - 简化代码，避免资源泄漏
   - 确保即使发生异常，资源也能正确关闭

## 最佳实践

1. **捕获具体异常而非通用Exception**
   - 优先捕获具体的异常类型，而不是直接捕获Exception
   - 这样可以针对不同类型的异常进行特定的处理

2. **异常处理应包含具体信息**
   - 在异常消息中提供足够的上下文信息
   - 不要使用空的catch块，这会隐藏错误

3. **适当使用自定义异常**
   - 对于业务特定的错误情况，创建自定义异常
   - 自定义异常应包含有用的错误信息和状态

4. **避免过度使用异常**
   - 不要使用异常来控制正常的程序流程
   - 对于可预期的错误情况，考虑使用返回值或状态代码

5. **正确处理finally块**
   - 不要在finally块中抛出新的异常，这会覆盖原始异常
   - 不要在finally块中使用return语句，这会覆盖try或catch中的返回值

6. **关闭所有资源**
   - 使用try-with-resources自动关闭资源
   - 对于不支持try-with-resources的代码，确保在finally块中关闭资源

## 快速入门提示

- 优先使用try-with-resources来管理资源
- 捕获异常时，从最具体的异常类型开始，到最通用的异常类型结束
- 在方法中抛出的异常应在方法签名中声明（受检异常）
- 自定义异常应继承适当的异常类（RuntimeException或Exception）
- 记录异常信息，便于调试和问题排查