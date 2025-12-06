# Java IO操作知识点

## 核心概念

Java IO（输入/输出）是用于处理输入和输出的API，主要位于`java.io`包中。Java 7引入了NIO.2（位于`java.nio`包），提供了更现代、更高效的IO操作。

## IO流分类

### 按操作数据类型分类
- **字节流**：处理字节数据（如图片、音频、视频等二进制文件）
  - `InputStream`/`OutputStream`：字节流的抽象基类
- **字符流**：处理字符数据（如文本文件）
  - `Reader`/`Writer`：字符流的抽象基类

### 按数据流向分类
- **输入流**：从外部源读取数据到程序中
- **输出流**：将程序中的数据写入到外部目标

### 按功能分类
- **节点流**：直接连接到数据源或目标的流
- **处理流**：对节点流进行包装，提供额外功能

## 字节流

### 基本字节流

```java
// 文件输入流
try (FileInputStream fis = new FileInputStream("input.txt")) {
    byte[] buffer = new byte[1024];
    int bytesRead;
    while ((bytesRead = fis.read(buffer)) != -1) {
        // 处理读取的数据
        System.out.write(buffer, 0, bytesRead);
    }
} catch (IOException e) {
    e.printStackTrace();
}

// 文件输出流
try (FileOutputStream fos = new FileOutputStream("output.txt")) {
    String data = "Hello, Java IO!";
    fos.write(data.getBytes());
} catch (IOException e) {
    e.printStackTrace();
}
```

### 缓冲字节流

```java
// 缓冲输入流
try (BufferedInputStream bis = new BufferedInputStream(new FileInputStream("input.txt"))) {
    byte[] buffer = new byte[1024];
    int bytesRead;
    while ((bytesRead = bis.read(buffer)) != -1) {
        System.out.write(buffer, 0, bytesRead);
    }
} catch (IOException e) {
    e.printStackTrace();
}

// 缓冲输出流
try (BufferedOutputStream bos = new BufferedOutputStream(new FileOutputStream("output.txt"))) {
    String data = "Hello, Buffered IO!";
    bos.write(data.getBytes());
    bos.flush(); // 确保数据写入文件
} catch (IOException e) {
    e.printStackTrace();
}
```

### 字节数组流

```java
// 字节数组输入流
byte[] data = {10, 20, 30, 40, 50};
try (ByteArrayInputStream bais = new ByteArrayInputStream(data)) {
    int byteRead;
    while ((byteRead = bais.read()) != -1) {
        System.out.print(byteRead + " ");
    }
} catch (IOException e) {
    e.printStackTrace();
}

// 字节数组输出流
try (ByteArrayOutputStream baos = new ByteArrayOutputStream()) {
    String message = "Hello, ByteArrayOutputStream!";
    baos.write(message.getBytes());
    
    // 获取写入的字节数组
    byte[] byteArray = baos.toByteArray();
    System.out.println(new String(byteArray));
} catch (IOException e) {
    e.printStackTrace();
}
```

## 字符流

### 基本字符流

```java
// 文件输入字符流
try (FileReader fr = new FileReader("input.txt")) {
    char[] buffer = new char[1024];
    int charsRead;
    while ((charsRead = fr.read(buffer)) != -1) {
        System.out.print(new String(buffer, 0, charsRead));
    }
} catch (IOException e) {
    e.printStackTrace();
}

// 文件输出字符流
try (FileWriter fw = new FileWriter("output.txt")) {
    String data = "Hello, Java Character IO!";
    fw.write(data);
    fw.flush();
} catch (IOException e) {
    e.printStackTrace();
}
```

### 缓冲字符流

```java
// 缓冲输入字符流
try (BufferedReader br = new BufferedReader(new FileReader("input.txt"))) {
    String line;
    while ((line = br.readLine()) != null) {
        System.out.println(line);
    }
} catch (IOException e) {
    e.printStackTrace();
}

// 缓冲输出字符流
try (BufferedWriter bw = new BufferedWriter(new FileWriter("output.txt"))) {
    bw.write("第一行内容");
    bw.newLine(); // 写入换行符
    bw.write("第二行内容");
    bw.flush();
} catch (IOException e) {
    e.printStackTrace();
}
```

### 转换流

```java
// 字节流到字符流的转换
// 输入转换流
try (InputStreamReader isr = new InputStreamReader(new FileInputStream("input.txt"), StandardCharsets.UTF_8);
     BufferedReader br = new BufferedReader(isr)) {
    String line;
    while ((line = br.readLine()) != null) {
        System.out.println(line);
    }
} catch (IOException e) {
    e.printStackTrace();
}

// 输出转换流
try (OutputStreamWriter osw = new OutputStreamWriter(new FileOutputStream("output.txt"), StandardCharsets.UTF_8);
     BufferedWriter bw = new BufferedWriter(osw)) {
    bw.write("UTF-8编码的内容");
    bw.flush();
} catch (IOException e) {
    e.printStackTrace();
}
```

## 打印流

```java
// 打印流 - 用于格式化输出
// 标准输出流（控制台）
System.out.println("标准输出");

// 文件打印流
try (PrintWriter pw = new PrintWriter(new FileWriter("output.txt"))) {
    pw.println("第一行");
    pw.printf("格式化输出: %d, %s\n", 42, "Java");
    pw.flush();
} catch (IOException e) {
    e.printStackTrace();
}

// 带自动刷新的打印流
try (PrintWriter pw = new PrintWriter(new FileWriter("output.txt"), true)) {
    // 启用自动刷新后，println、printf或format方法会自动刷新
    pw.println("自动刷新的内容");
    // 不需要手动调用flush()
} catch (IOException e) {
    e.printStackTrace();
}
```

## Java NIO (New IO)

### Channel和Buffer

```java
// 使用NIO读取文件
try (FileChannel channel = FileChannel.open(Paths.get("input.txt"), StandardOpenOption.READ)) {
    ByteBuffer buffer = ByteBuffer.allocate(1024);
    
    while (channel.read(buffer) != -1) {
        buffer.flip(); // 切换到读模式
        
        // 读取数据
        while (buffer.hasRemaining()) {
            System.out.print((char) buffer.get());
        }
        
        buffer.clear(); // 切换到写模式
    }
} catch (IOException e) {
    e.printStackTrace();
}

// 使用NIO写入文件
try (FileChannel channel = FileChannel.open(Paths.get("output.txt"), 
        StandardOpenOption.CREATE, StandardOpenOption.WRITE, StandardOpenOption.TRUNCATE_EXISTING)) {
    String data = "Hello, Java NIO!";
    ByteBuffer buffer = ByteBuffer.wrap(data.getBytes());
    channel.write(buffer);
} catch (IOException e) {
    e.printStackTrace();
}
```

### Buffer的核心方法

```java
// 创建缓冲区
ByteBuffer buffer = ByteBuffer.allocate(1024); // 分配堆内存
ByteBuffer directBuffer = ByteBuffer.allocateDirect(1024); // 分配直接内存

// 基本操作
buffer.put((byte) 65); // 写入数据
buffer.flip(); // 切换到读模式
byte b = buffer.get(); // 读取数据
buffer.clear(); // 清空缓冲区，准备重新写入
buffer.compact(); // 压缩缓冲区（保留未读数据）

// 缓冲区属性
int position = buffer.position(); // 当前位置
int limit = buffer.limit(); // 限制位置
int capacity = buffer.capacity(); // 容量
boolean hasRemaining = buffer.hasRemaining(); // 是否还有剩余数据
int remaining = buffer.remaining(); // 剩余数据量
```

### 文件操作（NIO.2）

```java
// Path和Files类
Path path = Paths.get("example.txt");

// 创建文件
try {
    Path newFile = Files.createFile(Paths.get("newfile.txt"));
    System.out.println("文件创建成功: " + newFile);
} catch (IOException e) {
    e.printStackTrace();
}

// 创建目录
try {
    Path newDir = Files.createDirectory(Paths.get("newdir"));
    System.out.println("目录创建成功: " + newDir);
} catch (IOException e) {
    e.printStackTrace();
}

// 递归创建目录
try {
    Path complexDir = Files.createDirectories(Paths.get("dir1/dir2/dir3"));
    System.out.println("复杂目录创建成功: " + complexDir);
} catch (IOException e) {
    e.printStackTrace();
}

// 复制文件
try {
    Files.copy(Paths.get("source.txt"), Paths.get("target.txt"), StandardCopyOption.REPLACE_EXISTING);
    System.out.println("文件复制成功");
} catch (IOException e) {
    e.printStackTrace();
}

// 移动文件
try {
    Files.move(Paths.get("old.txt"), Paths.get("new.txt"), StandardCopyOption.REPLACE_EXISTING);
    System.out.println("文件移动成功");
} catch (IOException e) {
    e.printStackTrace();
}

// 删除文件
try {
    Files.delete(Paths.get("fileToDelete.txt"));
    System.out.println("文件删除成功");
} catch (IOException e) {
    e.printStackTrace();
}

// 检查文件是否存在
boolean exists = Files.exists(Paths.get("example.txt"));

// 读取文件内容（Java 8+）
try {
    String content = Files.readString(Paths.get("example.txt"));
    System.out.println("文件内容: " + content);
} catch (IOException e) {
    e.printStackTrace();
}

// 写入文件内容（Java 8+）
try {
    Files.writeString(Paths.get("output.txt"), "使用Files.writeString写入的内容");
    System.out.println("文件写入成功");
} catch (IOException e) {
    e.printStackTrace();
}

// 按行读取文件
try {
    List<String> lines = Files.readAllLines(Paths.get("example.txt"));
    for (String line : lines) {
        System.out.println(line);
    }
} catch (IOException e) {
    e.printStackTrace();
}

// 遍历目录
Path dir = Paths.get(".");
try (DirectoryStream<Path> stream = Files.newDirectoryStream(dir)) {
    for (Path entry : stream) {
        System.out.println(entry.getFileName());
    }
} catch (IOException | DirectoryIteratorException e) {
    e.printStackTrace();
}

// 使用glob模式过滤
Path dir = Paths.get(".");
try (DirectoryStream<Path> stream = Files.newDirectoryStream(dir, "*.java")) {
    for (Path entry : stream) {
        System.out.println(entry.getFileName());
    }
} catch (IOException | DirectoryIteratorException e) {
    e.printStackTrace();
}
```

## 递归遍历目录（NIO.2）

```java
// 使用Files.walkFileTree递归遍历目录
Path startPath = Paths.get(".");
try {
    Files.walkFileTree(startPath, new SimpleFileVisitor<Path>() {
        @Override
        public FileVisitResult visitFile(Path file, BasicFileAttributes attrs) {
            System.out.println("文件: " + file);
            return FileVisitResult.CONTINUE;
        }
        
        @Override
        public FileVisitResult preVisitDirectory(Path dir, BasicFileAttributes attrs) {
            System.out.println("目录: " + dir);
            return FileVisitResult.CONTINUE;
        }
    });
} catch (IOException e) {
    e.printStackTrace();
}

// 使用Files.walk（Java 8+）
try (Stream<Path> stream = Files.walk(Paths.get("."), 3)) { // 最大深度为3
    stream.filter(Files::isRegularFile)
          .forEach(System.out::println);
} catch (IOException e) {
    e.printStackTrace();
}
```

## 文件属性操作

```java
// 读取文件属性
Path path = Paths.get("example.txt");
try {
    // 基本属性
    BasicFileAttributes attrs = Files.readAttributes(path, BasicFileAttributes.class);
    System.out.println("文件大小: " + attrs.size());
    System.out.println("创建时间: " + attrs.creationTime());
    System.out.println("最后修改时间: " + attrs.lastModifiedTime());
    System.out.println("是否是目录: " + attrs.isDirectory());
    System.out.println("是否是普通文件: " + attrs.isRegularFile());
    
    // 文件权限
    Set<PosixFilePermission> permissions = Files.getPosixFilePermissions(path);
    System.out.println("文件权限: " + permissions);
    
    // 设置文件权限（Unix系统）
    Set<PosixFilePermission> newPermissions = PosixFilePermissions.fromString("rw-r--r--");
    Files.setPosixFilePermissions(path, newPermissions);
    
    // 修改文件最后访问时间和修改时间
    FileTime lastAccessTime = FileTime.fromMillis(System.currentTimeMillis());
    FileTime lastModifiedTime = FileTime.fromMillis(System.currentTimeMillis());
    Files.setLastModifiedTime(path, lastModifiedTime);
} catch (IOException e) {
    e.printStackTrace();
}
```

## 序列化与反序列化

```java
// 序列化对象
public class Person implements Serializable {
    private static final long serialVersionUID = 1L;
    
    private String name;
    private int age;
    
    // transient关键字标记的字段不会被序列化
    private transient String secret;
    
    // 构造方法、getter和setter省略
}

// 序列化
Person person = new Person();
person.setName("张三");
person.setAge(30);
person.setSecret("这是个秘密");

try (FileOutputStream fos = new FileOutputStream("person.ser");
     ObjectOutputStream oos = new ObjectOutputStream(fos)) {
    oos.writeObject(person);
    System.out.println("对象序列化成功");
} catch (IOException e) {
    e.printStackTrace();
}

// 反序列化
try (FileInputStream fis = new FileInputStream("person.ser");
     ObjectInputStream ois = new ObjectInputStream(fis)) {
    Person deserializedPerson = (Person) ois.readObject();
    System.out.println("姓名: " + deserializedPerson.getName());
    System.out.println("年龄: " + deserializedPerson.getAge());
    System.out.println("秘密: " + deserializedPerson.getSecret()); // 将为null，因为是transient
    System.out.println("对象反序列化成功");
} catch (IOException | ClassNotFoundException e) {
    e.printStackTrace();
}
```

## 压缩与解压

```java
// ZIP文件压缩
try (ZipOutputStream zos = new ZipOutputStream(new FileOutputStream("archive.zip"))) {
    // 添加第一个文件
    String file1 = "file1.txt";
    ZipEntry entry1 = new ZipEntry(file1);
    zos.putNextEntry(entry1);
    Files.copy(Paths.get(file1), zos);
    zos.closeEntry();
    
    // 添加第二个文件
    String file2 = "file2.txt";
    ZipEntry entry2 = new ZipEntry(file2);
    zos.putNextEntry(entry2);
    Files.copy(Paths.get(file2), zos);
    zos.closeEntry();
    
    System.out.println("ZIP文件创建成功");
} catch (IOException e) {
    e.printStackTrace();
}

// ZIP文件解压
Path targetDir = Paths.get("unzipped");
Files.createDirectories(targetDir);

try (ZipInputStream zis = new ZipInputStream(new FileInputStream("archive.zip"))) {
    ZipEntry entry;
    while ((entry = zis.getNextEntry()) != null) {
        Path filePath = targetDir.resolve(entry.getName());
        if (!entry.isDirectory()) {
            Files.createDirectories(filePath.getParent());
            Files.copy(zis, filePath);
        } else {
            Files.createDirectories(filePath);
        }
        zis.closeEntry();
    }
    System.out.println("ZIP文件解压成功");
} catch (IOException e) {
    e.printStackTrace();
}
```

## 常见面试问题

1. **字节流和字符流的区别？**
   - 字节流处理字节数据，字符流处理字符数据
   - 字节流以字节（byte）为单位操作，字符流以字符（char）为单位操作
   - 字节流可用于任何类型的文件，字符流主要用于文本文件
   - 字符流会进行编码转换，字节流直接操作原始字节

2. **缓冲流的作用？**
   - 缓冲流通过内部缓冲区减少IO操作次数，提高性能
   - 缓冲输入流会一次性读取较多数据到缓冲区，避免频繁从磁盘读取
   - 缓冲输出流会先将数据写入缓冲区，当缓冲区满或调用flush()时才真正写入磁盘

3. **什么是NIO？与传统IO的区别？**
   - NIO（New IO）是Java 4引入的新IO API，提供了非阻塞IO操作
   - 主要特点：Channel（通道）、Buffer（缓冲区）、Selector（选择器）
   - NIO支持非阻塞IO，可以用一个线程处理多个连接
   - NIO提供了更高效的文件操作API（NIO.2）

4. **什么是直接缓冲区（Direct Buffer）和堆缓冲区（Heap Buffer）？**
   - 堆缓冲区：在JVM堆上分配的缓冲区，创建和销毁成本低，但IO操作需要复制
   - 直接缓冲区：在操作系统内存中分配的缓冲区，创建和销毁成本高，但IO操作不需要复制，性能更好
   - 直接缓冲区适合长时间存在且频繁使用的缓冲区

5. **序列化的作用？transient关键字的作用？**
   - 序列化：将对象转换为字节序列以便存储或传输
   - 反序列化：将字节序列恢复为对象
   - transient关键字：标记不需要被序列化的字段

6. **File和Path的区别？**
   - File是传统IO中的类，Path是NIO.2中的接口
   - Path提供了更丰富的路径操作方法
   - NIO.2的Files类提供了大量静态方法操作文件，比File类的方法更高效、功能更丰富

7. **try-with-resources的作用？**
   - 自动关闭实现了AutoCloseable接口的资源
   - 简化代码，确保资源正确关闭，避免资源泄漏
   - 即使发生异常，资源也能正确关闭

## 最佳实践

1. **总是关闭资源**
   ```java
   // 好的做法：使用try-with-resources
   try (FileInputStream fis = new FileInputStream("file.txt")) {
       // 使用fis
   }
   
   // 不好的做法：可能忘记关闭资源
   FileInputStream fis = new FileInputStream("file.txt");
   // 使用fis
   // 没有fis.close()
   ```

2. **选择合适的流**
   - 文本文件：使用字符流（Reader/Writer及其子类）
   - 二进制文件：使用字节流（InputStream/OutputStream及其子类）
   - 提高性能：使用缓冲流（BufferedXXX）

3. **指定字符编码**
   ```java
   // 明确指定字符编码
   try (BufferedReader reader = new BufferedReader(
           new InputStreamReader(new FileInputStream("file.txt"), StandardCharsets.UTF_8))) {
       // 读取文件
   }
   ```

4. **使用NIO.2进行文件操作**
   - Files类提供了更简洁、更强大的文件操作方法
   - Path接口提供了更丰富的路径操作

5. **避免频繁的IO操作**
   - 使用缓冲区批量读写数据
   - 合并小的写操作

6. **处理大文件时使用NIO**
   - 对于大文件，使用FileChannel和ByteBuffer可以更高效地处理
   - 考虑使用内存映射文件（MappedByteBuffer）

7. **正确处理文件路径**
   - 使用Paths.get()而不是直接拼接字符串
   - 使用Path.resolve()解析相对路径

8. **异常处理**
   - 捕获具体的IO异常而不是通用Exception
   - 记录详细的错误信息，包括文件路径

## 快速入门提示

1. **从基本流开始学习**
   - 先掌握FileInputStream/FileOutputStream和FileReader/FileWriter
   - 理解字节流和字符流的区别

2. **熟悉try-with-resources语法**
   - 这是现代Java中处理资源的标准方式
   - 简化代码并避免资源泄漏

3. **学习NIO.2的文件操作**
   - Files和Path类是处理文件的现代方式
   - 提供了丰富的静态方法，使用更简单

4. **实践序列化和压缩**
   - 了解对象序列化的原理和应用场景
   - 学习如何创建和读取压缩文件

5. **理解缓冲区的工作原理**
   - 缓冲区是NIO的核心概念
   - 掌握position、limit、capacity的含义和flip()、clear()、compact()等方法

6. **性能优化**
   - 使用缓冲流提高IO性能
   - 对于大文件操作，考虑使用NIO和内存映射文件

7. **注意字符编码**
   - 在处理文本文件时，始终明确指定字符编码
   - 避免平台默认编码导致的问题