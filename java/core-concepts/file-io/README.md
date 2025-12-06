# Java 文件 I/O 核心概念速查

## 核心概念

### 文件基础操作

```java
import java.io.File;
import java.io.IOException;

// 创建文件
File file = new File("example.txt");
boolean created = file.createNewFile();

// 创建目录
File dir = new File("example_dir");
dir.mkdir(); // 创建单级目录
dir.mkdirs(); // 创建多级目录

// 删除文件/目录
file.delete();
dir.delete();

// 文件属性检查
boolean exists = file.exists();
boolean isFile = file.isFile();
boolean isDir = file.isDirectory();
long length = file.length();
```

### 字节流

```java
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;

// 文件读取 - FileInputStream
try (FileInputStream fis = new FileInputStream("input.txt")) {
    int data;
    while ((data = fis.read()) != -1) {
        System.out.print((char) data);
    }
} catch (IOException e) {
    e.printStackTrace();
}

// 文件写入 - FileOutputStream
try (FileOutputStream fos = new FileOutputStream("output.txt")) {
    String content = "Hello, Java File I/O!";
    fos.write(content.getBytes());
} catch (IOException e) {
    e.printStackTrace();
}
```

### 字符流

```java
import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;

// 字符读取 - FileReader
try (FileReader reader = new FileReader("input.txt")) {
    int data;
    while ((data = reader.read()) != -1) {
        System.out.print((char) data);
    }
} catch (IOException e) {
    e.printStackTrace();
}

// 字符写入 - FileWriter
try (FileWriter writer = new FileWriter("output.txt")) {
    writer.write("Hello, Java Character Streams!");
} catch (IOException e) {
    e.printStackTrace();
}
```

### 缓冲流

```java
import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;

// 缓冲读取
try (BufferedReader br = new BufferedReader(new FileReader("input.txt"))) {
    String line;
    while ((line = br.readLine()) != null) {
        System.out.println(line);
    }
} catch (IOException e) {
    e.printStackTrace();
}

// 缓冲写入
try (BufferedWriter bw = new BufferedWriter(new FileWriter("output.txt"))) {
    bw.write("Line 1");
    bw.newLine();
    bw.write("Line 2");
} catch (IOException e) {
    e.printStackTrace();
}
```

### 数据流

```java
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;

// 数据写入
try (DataOutputStream dos = new DataOutputStream(new FileOutputStream("data.bin"))) {
    dos.writeInt(42);
    dos.writeDouble(3.14);
    dos.writeUTF("Hello");
} catch (IOException e) {
    e.printStackTrace();
}

// 数据读取
try (DataInputStream dis = new DataInputStream(new FileInputStream("data.bin"))) {
    int intValue = dis.readInt();
    double doubleValue = dis.readDouble();
    String stringValue = dis.readUTF();
    System.out.println(intValue + ", " + doubleValue + ", " + stringValue);
} catch (IOException e) {
    e.printStackTrace();
}
```

### 对象序列化

```java
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.ObjectInputStream;
import java.io.ObjectOutputStream;
import java.io.Serializable;
import java.io.IOException;

// 可序列化类
class Person implements Serializable {
    private static final long serialVersionUID = 1L;
    private String name;
    private int age;
    
    public Person(String name, int age) {
        this.name = name;
        this.age = age;
    }
    
    @Override
    public String toString() {
        return "Person{name='" + name + "', age=" + age + "}";
    }
}

// 对象写入
Person person = new Person("Alice", 30);
try (ObjectOutputStream oos = new ObjectOutputStream(new FileOutputStream("person.ser"))) {
    oos.writeObject(person);
} catch (IOException e) {
    e.printStackTrace();
}

// 对象读取
try (ObjectInputStream ois = new ObjectInputStream(new FileInputStream("person.ser"))) {
    Person deserializedPerson = (Person) ois.readObject();
    System.out.println(deserializedPerson);
} catch (IOException | ClassNotFoundException e) {
    e.printStackTrace();
}
```

### NIO 文件通道

```java
import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.channels.FileChannel;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.nio.file.Files;

// 使用NIO写入文件
try (FileChannel channel = FileChannel.open(
        Path.of("nio_output.txt"), 
        StandardOpenOption.CREATE, 
        StandardOpenOption.WRITE)) {
    String content = "Hello, Java NIO!";
    ByteBuffer buffer = ByteBuffer.wrap(content.getBytes());
    channel.write(buffer);
} catch (IOException e) {
    e.printStackTrace();
}

// 使用NIO读取文件
try (FileChannel channel = FileChannel.open(Path.of("nio_output.txt"))) {
    ByteBuffer buffer = ByteBuffer.allocate(1024);
    int bytesRead = channel.read(buffer);
    
    if (bytesRead > 0) {
        buffer.flip();
        byte[] data = new byte[buffer.limit()];
        buffer.get(data);
        System.out.println(new String(data));
    }
} catch (IOException e) {
    e.printStackTrace();
}
```

### Paths 和 Files 工具类 (Java NIO.2)

```java
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.Files;
import java.io.IOException;
import java.util.List;

// 创建Path对象
Path path = Paths.get("example.txt");

// 读取所有行
List<String> lines = Files.readAllLines(path);
for (String line : lines) {
    System.out.println(line);
}

// 写入文件
String content = "Hello, Java NIO.2!";
Files.write(path, content.getBytes());

// 复制文件
Path source = Paths.get("source.txt");
Path target = Paths.get("target.txt");
Files.copy(source, target, java.nio.file.StandardCopyOption.REPLACE_EXISTING);

// 移动/重命名文件
Files.move(source, target, java.nio.file.StandardCopyOption.REPLACE_EXISTING);
```

## 常见面试问题

1. **字节流和字符流的区别是什么？**
   - 字节流处理原始字节数据，用于处理图像、视频等二进制文件
   - 字符流处理字符数据，内部使用缓冲区，并处理字符编码转换

2. **什么是缓冲流？它的作用是什么？**
   - 缓冲流是包装底层流的装饰器，通过缓冲区减少磁盘I/O操作次数
   - 常见的缓冲流有BufferedReader、BufferedWriter、BufferedInputStream、BufferedOutputStream

3. **什么是序列化和反序列化？**
   - 序列化：将对象转换为字节序列的过程
   - 反序列化：将字节序列恢复为对象的过程
   - 实现Serializable接口的类才能被序列化

4. **Java NIO和传统IO的区别是什么？**
   - NIO基于缓冲区，支持非阻塞I/O操作
   - NIO提供了Channel、Buffer和Selector等组件
   - NIO适用于高并发、大量连接的场景

5. **如何高效地读写大文件？**
   - 使用缓冲流减少I/O次数
   - 使用NIO的FileChannel进行零拷贝操作
   - 对于超大文件，可以使用RandomAccessFile进行分块读写

## 最佳实践

1. **使用try-with-resources语句**：自动关闭资源，避免资源泄漏
2. **选择合适的流类型**：根据数据类型选择字节流或字符流
3. **使用缓冲**：使用缓冲流提高性能
4. **异常处理**：正确捕获和处理I/O异常
5. **释放资源**：确保流资源在使用完毕后被正确关闭
6. **文件路径处理**：使用Path和Paths类处理文件路径，提高跨平台兼容性

## 快速入门提示

- 对于文本文件，优先使用字符流（Reader/Writer）和NIO.2的Files工具类
- 对于二进制文件，使用字节流（InputStream/OutputStream）或NIO的Channel
- 处理大型文件时，考虑使用NIO或缓冲流进行分块处理
- 始终使用try-with-resources确保资源正确关闭
- 注意文件编码问题，特别是在处理文本文件时