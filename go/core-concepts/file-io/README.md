# Go语言文件I/O知识点

## 核心概念速查

### 1. 文件基础操作
- **概念**：文件操作是程序与外部存储系统交互的方式
- **主要操作**：打开、读取、写入、关闭文件
- **核心包**：
  - `os`：提供基础文件操作（打开、关闭等）
  - `io`：提供通用I/O接口
  - `ioutil`（Go 1.16+已弃用）：提供方便的I/O工具函数
  - `bufio`：提供带缓冲的I/O操作
- **文件模式**：
  - `os.O_RDONLY`：只读模式
  - `os.O_WRONLY`：只写模式
  - `os.O_RDWR`：读写模式
  - `os.O_CREATE`：文件不存在时创建
  - `os.O_APPEND`：追加模式
  - `os.O_TRUNC`：截断现有内容
- **快速示例**：
  ```go
  // 基本文件操作
  func basicFileOperations() {
      // 打开文件（默认只读模式）
      file, err := os.Open("example.txt")
      if err != nil {
          fmt.Printf("无法打开文件: %v\n", err)
          return
      }
      defer file.Close() // 确保文件被关闭
      
      // 读取文件内容
      data := make([]byte, 100)
      n, err := file.Read(data)
      if err != nil {
          fmt.Printf("读取错误: %v\n", err)
          return
      }
      fmt.Printf("读取到 %d 字节: %s\n", n, string(data[:n]))
      
      // 创建并写入文件
      writeFile, err := os.Create("output.txt") // 创建或截断文件
      if err != nil {
          fmt.Printf("无法创建文件: %v\n", err)
          return
      }
      defer writeFile.Close()
      
      bytesWritten, err := writeFile.Write([]byte("Hello, Go!\n"))
      if err != nil {
          fmt.Printf("写入错误: %v\n", err)
          return
      }
      fmt.Printf("写入了 %d 字节\n", bytesWritten)
      
      // 追加写入
      appendFile, err := os.OpenFile("output.txt", os.O_WRONLY|os.O_APPEND, 0644)
      if err != nil {
          fmt.Printf("无法打开文件追加: %v\n", err)
          return
      }
      defer appendFile.Close()
      
      appendFile.Write([]byte("This is appended content.\n"))
  }
  ```

### 2. 文件读写详解
- **一次性读写**：
  - `os.ReadFile()`：一次性读取整个文件内容
  - `os.WriteFile()`：一次性写入整个文件内容
- **分块读写**：
  - `file.Read()`：从文件读取数据到缓冲区
  - `file.Write()`：将缓冲区数据写入文件
- **带偏移量读写**：
  - `file.ReadAt()`：从指定偏移量读取数据
  - `file.WriteAt()`：写入数据到指定偏移量
- **行读写**：
  - `bufio.Scanner`：按行读取文件内容
- **二进制读写**：
  - `encoding/binary`：处理二进制数据
- **快速示例**：
  ```go
  // 各种文件读写方法
  func fileReadWriteMethods() {
      // 一次性读取整个文件（Go 1.16+）
      content, err := os.ReadFile("example.txt")
      if err != nil {
          fmt.Printf("读取文件错误: %v\n", err)
      } else {
          fmt.Printf("文件内容: %s\n", string(content))
      }
      
      // 一次性写入整个文件（Go 1.16+）
      data := []byte("This is a test file.\nIt contains multiple lines.\n")
      err = os.WriteFile("test_write.txt", data, 0644)
      if err != nil {
          fmt.Printf("写入文件错误: %v\n", err)
      } else {
          fmt.Println("文件写入成功")
      }
      
      // 分块读取
      file, err := os.Open("large_file.txt")
      if err != nil {
          fmt.Printf("无法打开文件: %v\n", err)
          return
      }
      defer file.Close()
      
      buffer := make([]byte, 1024) // 1KB缓冲区
      for {
          n, err := file.Read(buffer)
          if err == io.EOF {
              break // 文件读取完毕
          }
          if err != nil {
              fmt.Printf("读取错误: %v\n", err)
              break
          }
          fmt.Printf("读取 %d 字节: %s\n", n, string(buffer[:n]))
      }
      
      // 按行读取
      scanFile, err := os.Open("example.txt")
      if err != nil {
          fmt.Printf("无法打开文件: %v\n", err)
          return
      }
      defer scanFile.Close()
      
      scanner := bufio.NewScanner(scanFile)
      for scanner.Scan() {
          fmt.Println("行内容:", scanner.Text())
      }
      
      if err := scanner.Err(); err != nil {
          fmt.Printf("扫描错误: %v\n", err)
      }
  }
  ```

### 3. 缓冲区操作
- **概念**：缓冲区是内存中的临时存储区域，用于减少I/O操作次数
- **缓冲读写器**：
  - `bufio.NewReader()`：创建带缓冲的读取器
  - `bufio.NewWriter()`：创建带缓冲的写入器
- **缓冲大小**：
  - 默认缓冲区大小：4096字节（4KB）
  - 可以指定自定义缓冲区大小
- **重要方法**：
  - `reader.ReadString()`：读取直到指定分隔符
  - `writer.WriteString()`：写入字符串
  - `writer.Flush()`：刷新缓冲区到底层文件
- **快速示例**：
  ```go
  // 缓冲区操作示例
  func bufferOperations() {
      // 创建带缓冲的读取器
      file, err := os.Open("example.txt")
      if err != nil {
          fmt.Printf("无法打开文件: %v\n", err)
          return
      }
      defer file.Close()
      
      // 创建默认缓冲区大小的读取器
      reader := bufio.NewReader(file)
      
      // 按行读取（指定分隔符）
      for {
          line, err := reader.ReadString('\n')
          if err == io.EOF {
              // 处理最后一行（如果不以换行符结束）
              if line != "" {
                  fmt.Println("最后一行:", line)
              }
              break
          }
          if err != nil {
              fmt.Printf("读取错误: %v\n", err)
              break
          }
          fmt.Print("读取行:", line)
      }
      
      // 创建带缓冲的写入器
      writeFile, err := os.Create("buffered_output.txt")
      if err != nil {
          fmt.Printf("无法创建文件: %v\n", err)
          return
      }
      defer writeFile.Close()
      
      // 创建自定义缓冲区大小的写入器（8KB）
      writer := bufio.NewWriterSize(writeFile, 8*1024)
      
      // 写入多行数据
      for i := 1; i <= 5; i++ {
          writer.WriteString(fmt.Sprintf("这是第 %d 行数据\n", i))
      }
      
      // 重要：刷新缓冲区到文件
      err = writer.Flush()
      if err != nil {
          fmt.Printf("刷新缓冲区错误: %v\n", err)
      } else {
          fmt.Println("数据已写入文件")
      }
      
      // 使用ioutil写入（Go 1.15及以下）
      // 在Go 1.16+中已弃用，建议使用os.WriteFile
      // ioutil.WriteFile("ioutil_output.txt", []byte("使用ioutil写入"), 0644)
  }
  ```

### 4. 文件信息和状态
- **文件信息**：
  - `os.Stat()`：获取文件或目录的信息
  - `os.Lstat()`：类似于Stat，但不跟随符号链接
- **文件状态结构体**：
  - `os.FileInfo`：包含文件大小、修改时间、权限等信息
- **常用方法**：
  - `info.Name()`：获取文件名
  - `info.Size()`：获取文件大小（字节）
  - `info.Mode()`：获取文件权限模式
  - `info.ModTime()`：获取修改时间
  - `info.IsDir()`：判断是否为目录
- **文件权限**：
  - Unix权限模式（如0644表示读写权限）
- **快速示例**：
  ```go
  // 文件信息和状态操作
  func fileInfoOperations() {
      // 获取文件信息
      info, err := os.Stat("example.txt")
      if err != nil {
          fmt.Printf("获取文件信息错误: %v\n", err)
          return
      }
      
      // 打印文件信息
      fmt.Printf("文件名: %s\n", info.Name())
      fmt.Printf("文件大小: %d 字节\n", info.Size())
      fmt.Printf("文件模式: %s\n", info.Mode())
      fmt.Printf("修改时间: %s\n", info.ModTime())
      fmt.Printf("是否为目录: %t\n", info.IsDir())
      
      // 检查文件是否存在
      _, err = os.Stat("non_existent_file.txt")
      if os.IsNotExist(err) {
          fmt.Println("文件不存在")
      }
      
      // 判断是常规文件还是目录
      if info.Mode().IsRegular() {
          fmt.Println("这是一个常规文件")
      } else if info.Mode().IsDir() {
          fmt.Println("这是一个目录")
      }
      
      // 检查文件权限
      fmt.Printf("文件权限: %v\n", info.Mode().Perm())
      
      // 检查是否可读
      if info.Mode().Perm()&0400 != 0 { // 用户可读权限
          fmt.Println("文件对当前用户可读")
      }
      
      // 检查是否可写
      if info.Mode().Perm()&0200 != 0 { // 用户可写权限
          fmt.Println("文件对当前用户可写")
      }
  }
  ```

### 5. 目录操作
- **目录创建**：
  - `os.Mkdir()`：创建单个目录
  - `os.MkdirAll()`：递归创建目录结构
- **目录读取**：
  - `os.ReadDir()`：读取目录内容（Go 1.16+）
  - `ioutil.ReadDir()`：读取目录内容（已弃用）
- **目录删除**：
  - `os.Remove()`：删除单个文件或空目录
  - `os.RemoveAll()`：递归删除目录及其内容
- **目录遍历**：
  - 手动实现递归遍历
- **文件重命名和移动**：
  - `os.Rename()`：重命名或移动文件/目录
- **快速示例**：
  ```go
  // 目录操作示例
  func directoryOperations() {
      // 创建单个目录
      err := os.Mkdir("new_dir", 0755) // 0755表示rwxr-xr-x权限
      if err != nil {
          fmt.Printf("创建目录错误: %v\n", err)
      } else {
          fmt.Println("单个目录创建成功")
      }
      
      // 递归创建目录结构
      err = os.MkdirAll("parent/child/grandchild", 0755)
      if err != nil {
          fmt.Printf("创建目录结构错误: %v\n", err)
      } else {
          fmt.Println("目录结构创建成功")
      }
      
      // 读取目录内容（Go 1.16+）
      entries, err := os.ReadDir(".")
      if err != nil {
          fmt.Printf("读取目录错误: %v\n", err)
          return
      }
      
      fmt.Println("当前目录内容:")
      for _, entry := range entries {
          if entry.IsDir() {
              fmt.Printf("[目录] %s\n", entry.Name())
          } else {
              info, _ := entry.Info()
              fmt.Printf("[文件] %s (%d 字节)\n", entry.Name(), info.Size())
          }
      }
      
      // 重命名/移动文件
      err = os.Rename("old_name.txt", "new_name.txt")
      if err != nil {
          fmt.Printf("重命名错误: %v\n", err)
      } else {
          fmt.Println("文件重命名成功")
      }
      
      // 删除空目录
      err = os.Remove("new_dir")
      if err != nil {
          fmt.Printf("删除目录错误: %v\n", err)
      } else {
          fmt.Println("空目录删除成功")
      }
      
      // 递归删除目录结构
      err = os.RemoveAll("parent")
      if err != nil {
          fmt.Printf("递归删除目录错误: %v\n", err)
      } else {
          fmt.Println("目录结构递归删除成功")
      }
      
      // 递归遍历目录示例
      fmt.Println("\n递归遍历目录:")
      walkDir(".", 0)
  }
  
  // 递归遍历目录函数
  func walkDir(path string, level int) {
      entries, err := os.ReadDir(path)
      if err != nil {
          fmt.Printf("读取目录 %s 错误: %v\n", path, err)
          return
      }
      
      indent := strings.Repeat("  ", level)
      
      for _, entry := range entries {
          fmt.Printf("%s%s", indent, entry.Name())
          
          if entry.IsDir() {
              fmt.Println("/")
              // 递归遍历子目录
              walkDir(filepath.Join(path, entry.Name()), level+1)
          } else {
              info, _ := entry.Info()
              fmt.Printf(" (%d 字节)\n", info.Size())
          }
      }
  }
  ```

### 6. 文件锁和并发控制
- **文件锁概念**：防止多个进程同时修改同一文件
- **文件锁类型**：
  - 读锁（共享锁）：多个进程可以同时读取
  - 写锁（排他锁）：只有一个进程可以写入
- **在Go中的实现**：
  - `golang.org/x/sys/unix`：Unix系统文件锁
  - `syscall`：系统调用实现文件锁
- **并发安全的文件操作**：
  - 使用互斥锁（sync.Mutex）保护文件操作
- **原子写入**：
  - 先写入临时文件，再原子性重命名
- **快速示例**：
  ```go
  // 并发安全的文件操作
  func concurrentFileOperations() {
      // 使用互斥锁保护文件操作
      var fileMutex sync.Mutex
      
      // 并发写入函数
      writeToFile := func(content string, id int) {
          fileMutex.Lock() // 获取锁
          defer fileMutex.Unlock() // 确保释放锁
          
          file, err := os.OpenFile("concurrent_output.txt", os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0644)
          if err != nil {
              fmt.Printf("goroutine %d: 无法打开文件: %v\n", id, err)
              return
          }
          defer file.Close()
          
          _, err = file.WriteString(fmt.Sprintf("Goroutine %d: %s\n", id, content))
          if err != nil {
              fmt.Printf("goroutine %d: 写入错误: %v\n", id, err)
          }
      }
      
      // 启动多个goroutine并发写入
      var wg sync.WaitGroup
      for i := 1; i <= 10; i++ {
          wg.Add(1)
          go func(id int) {
              defer wg.Done()
              writeToFile(fmt.Sprintf("这是来自goroutine %d的消息", id), id)
          }(i)
      }
      
      wg.Wait()
      fmt.Println("所有goroutine完成写入")
      
      // 原子写入示例
      atomicWriteExample()
  }
  
  // 原子写入函数
  func atomicWriteExample() {
      content := "这是原子写入的内容"
      
      // 临时文件路径
      tempFile := "target.txt.tmp"
      targetFile := "target.txt"
      
      // 写入临时文件
      err := os.WriteFile(tempFile, []byte(content), 0644)
      if err != nil {
          fmt.Printf("写入临时文件错误: %v\n", err)
          return
      }
      
      // 原子性重命名（在大多数文件系统上是原子操作）
      err = os.Rename(tempFile, targetFile)
      if err != nil {
          fmt.Printf("重命名文件错误: %v\n", err)
          // 清理临时文件
          os.Remove(tempFile)
          return
      }
      
      fmt.Println("原子写入成功完成")
  }
  ```

### 7. 文件压缩和解压缩
- **压缩格式支持**：
  - ZIP、GZIP、TAR等
- **核心包**：
  - `archive/zip`：ZIP文件处理
  - `compress/gzip`：GZIP压缩
  - `archive/tar`：TAR归档处理
- **压缩操作**：
  - 创建压缩文件
  - 添加文件到压缩包
- **解压操作**：
  - 解压压缩包
  - 读取压缩文件内容
- **快速示例**：
  ```go
  // 文件压缩和解压缩示例
  func fileCompression() {
      // GZIP压缩示例
      gzipCompress("example.txt", "example.txt.gz")
      gzipDecompress("example.txt.gz", "decompressed.txt")
      
      // ZIP压缩示例
      zipFiles := []string{"example.txt", "output.txt"}
      createZipFile("archive.zip", zipFiles)
      extractZipFile("archive.zip", "./extracted/")
  }
  
  // GZIP压缩函数
  func gzipCompress(source, target string) {
      // 打开源文件
      sourceFile, err := os.Open(source)
      if err != nil {
          fmt.Printf("无法打开源文件: %v\n", err)
          return
      }
      defer sourceFile.Close()
      
      // 创建目标GZIP文件
      targetFile, err := os.Create(target)
      if err != nil {
          fmt.Printf("无法创建目标文件: %v\n", err)
          return
      }
      defer targetFile.Close()
      
      // 创建GZIP写入器
      gzipWriter := gzip.NewWriter(targetFile)
      defer gzipWriter.Close()
      
      // 复制内容到GZIP写入器
      _, err = io.Copy(gzipWriter, sourceFile)
      if err != nil {
          fmt.Printf("压缩错误: %v\n", err)
          return
      }
      
      fmt.Printf("文件 %s 已压缩为 %s\n", source, target)
  }
  
  // GZIP解压函数
  func gzipDecompress(source, target string) {
      // 打开GZIP文件
      sourceFile, err := os.Open(source)
      if err != nil {
          fmt.Printf("无法打开GZIP文件: %v\n", err)
          return
      }
      defer sourceFile.Close()
      
      // 创建GZIP读取器
      gzipReader, err := gzip.NewReader(sourceFile)
      if err != nil {
          fmt.Printf("创建GZIP读取器错误: %v\n", err)
          return
      }
      defer gzipReader.Close()
      
      // 创建目标文件
      targetFile, err := os.Create(target)
      if err != nil {
          fmt.Printf("无法创建目标文件: %v\n", err)
          return
      }
      defer targetFile.Close()
      
      // 复制内容到目标文件
      _, err = io.Copy(targetFile, gzipReader)
      if err != nil {
          fmt.Printf("解压错误: %v\n", err)
          return
      }
      
      fmt.Printf("文件 %s 已解压为 %s\n", source, target)
  }
  
  // 创建ZIP文件函数
  func createZipFile(zipFile string, files []string) {
      // 创建ZIP文件
      archive, err := os.Create(zipFile)
      if err != nil {
          fmt.Printf("无法创建ZIP文件: %v\n", err)
          return
      }
      defer archive.Close()
      
      // 创建ZIP写入器
      zipWriter := zip.NewWriter(archive)
      defer zipWriter.Close()
      
      // 添加文件到ZIP
      for _, file := range files {
          addFileToZip(zipWriter, file)
      }
      
      fmt.Printf("ZIP文件 %s 创建成功\n", zipFile)
  }
  
  // 向ZIP添加文件函数
  func addFileToZip(zipWriter *zip.Writer, filename string) {
      file, err := os.Open(filename)
      if err != nil {
          fmt.Printf("无法打开文件 %s: %v\n", filename, err)
          return
      }
      defer file.Close()
      
      info, err := file.Stat()
      if err != nil {
          fmt.Printf("获取文件信息错误: %v\n", err)
          return
      }
      
      // 创建ZIP文件头
      header, err := zip.FileInfoHeader(info)
      if err != nil {
          fmt.Printf("创建ZIP文件头错误: %v\n", err)
          return
      }
      
      // 设置压缩方法
      header.Method = zip.Deflate
      
      // 创建ZIP文件写入器
      writer, err := zipWriter.CreateHeader(header)
      if err != nil {
          fmt.Printf("创建ZIP文件写入器错误: %v\n", err)
          return
      }
      
      // 复制文件内容
      _, err = io.Copy(writer, file)
      if err != nil {
          fmt.Printf("复制文件内容错误: %v\n", err)
      }
  }
  
  // 解压ZIP文件函数
  func extractZipFile(zipFile, targetDir string) {
      // 创建目标目录
      os.MkdirAll(targetDir, 0755)
      
      // 打开ZIP文件
      reader, err := zip.OpenReader(zipFile)
      if err != nil {
          fmt.Printf("无法打开ZIP文件: %v\n", err)
          return
      }
      defer reader.Close()
      
      // 解压每个文件
      for _, file := range reader.File {
          extractFile(file, targetDir)
      }
      
      fmt.Printf("ZIP文件 %s 解压到 %s\n", zipFile, targetDir)
  }
  
  // 解压单个文件函数
  func extractFile(file *zip.File, targetDir string) {
      // 打开ZIP中的文件
      source, err := file.Open()
      if err != nil {
          fmt.Printf("无法打开ZIP中的文件: %v\n", err)
          return
      }
      defer source.Close()
      
      // 构造目标文件路径
      targetPath := filepath.Join(targetDir, file.Name)
      
      // 如果是目录，创建目录
      if file.FileInfo().IsDir() {
          os.MkdirAll(targetPath, file.Mode())
          return
      }
      
      // 确保目标目录存在
      os.MkdirAll(filepath.Dir(targetPath), 0755)
      
      // 创建目标文件
      target, err := os.OpenFile(targetPath, os.O_WRONLY|os.O_CREATE|os.O_TRUNC, file.Mode())
      if err != nil {
          fmt.Printf("无法创建目标文件: %v\n", err)
          return
      }
      defer target.Close()
      
      // 复制内容
      _, err = io.Copy(target, source)
      if err != nil {
          fmt.Printf("复制文件内容错误: %v\n", err)
      }
  }
  ```

### 8. 临时文件和目录
- **临时文件概念**：程序运行过程中创建的、不需要长期保存的文件
- **临时文件API**：
  - `ioutil.TempFile()`（Go 1.15及以下）
  - `os.CreateTemp()`（Go 1.16+）：创建临时文件
  - `os.MkdirTemp()`（Go 1.16+）：创建临时目录
- **临时文件特点**：
  - 自动生成唯一文件名
  - 位于系统临时目录
  - 程序结束后通常需要手动删除
- **快速示例**：
  ```go
  // 临时文件和目录操作
  func tempFilesOperations() {
      // 创建临时文件（Go 1.16+）
      tempFile, err := os.CreateTemp(".", "temp-*.txt") // 在当前目录创建，前缀为temp-，后缀为.txt
      if err != nil {
          fmt.Printf("创建临时文件错误: %v\n", err)
          return
      }
      
      // 获取临时文件路径
      tempFilePath := tempFile.Name()
      fmt.Printf("创建临时文件: %s\n", tempFilePath)
      
      // 写入一些数据
      tempFile.WriteString("这是临时文件内容\n")
      tempFile.Close() // 关闭文件
      
      // 操作完成后删除临时文件
      defer func() {
          os.Remove(tempFilePath)
          fmt.Printf("临时文件 %s 已删除\n", tempFilePath)
      }()
      
      // 读取临时文件内容
      content, _ := os.ReadFile(tempFilePath)
      fmt.Printf("临时文件内容: %s\n", string(content))
      
      // 创建临时目录（Go 1.16+）
      tempDir, err := os.MkdirTemp(".", "temp-dir-*")
      if err != nil {
          fmt.Printf("创建临时目录错误: %v\n", err)
          return
      }
      
      fmt.Printf("创建临时目录: %s\n", tempDir)
      
      // 操作完成后删除临时目录
      defer func() {
          os.RemoveAll(tempDir)
          fmt.Printf("临时目录 %s 已删除\n", tempDir)
      }()
      
      // 在临时目录中创建文件
      tempFileInDir, _ := os.Create(filepath.Join(tempDir, "test.txt"))
      tempFileInDir.WriteString("临时目录中的文件\n")
      tempFileInDir.Close()
      
      // 列出临时目录内容
      entries, _ := os.ReadDir(tempDir)
      fmt.Println("临时目录内容:")
      for _, entry := range entries {
          fmt.Println("  -", entry.Name())
      }
  }
  ```

### 9. 文件监控和变化检测
- **文件监控概念**：监控文件或目录的变化（创建、修改、删除等）
- **实现方式**：
  - 轮询检查（简单但效率低）
  - 操作系统事件通知（高效）
- **第三方库**：
  - `github.com/fsnotify/fsnotify`：跨平台文件系统通知库
- **应用场景**：
  - 热重载配置文件
  - 监控日志文件变化
  - 实时文件同步
- **快速示例**：
  ```go
  // 文件监控示例（使用fsnotify库）
  func fileMonitoring() {
      fmt.Println("文件监控示例（需要导入github.com/fsnotify/fsnotify）")
      fmt.Println("以下是基本实现思路：")
      fmt.Println(`
  // 导入fsnotify库
  // import "github.com/fsnotify/fsnotify"
  
  // 创建监控器
  watcher, err := fsnotify.NewWatcher()
  if err != nil {
      log.Fatal(err)
  }
  defer watcher.Close()
  
  // 添加要监控的文件或目录
  err = watcher.Add("config.json")
  if err != nil {
      log.Fatal(err)
  }
  
  // 监控事件
  go func() {
      for {
          select {
          case event, ok := <-watcher.Events:
              if !ok {
                  return
              }
              
              // 文件被修改
              if event.Op&fsnotify.Write == fsnotify.Write {
                  fmt.Println("文件被修改:", event.Name)
                  // 重新加载配置等操作
              }
              
              // 文件被删除
              if event.Op&fsnotify.Remove == fsnotify.Remove {
                  fmt.Println("文件被删除:", event.Name)
              }
              
              // 文件被重命名
              if event.Op&fsnotify.Rename == fsnotify.Rename {
                  fmt.Println("文件被重命名:", event.Name)
              }
              
              // 文件被创建
              if event.Op&fsnotify.Create == fsnotify.Create {
                  fmt.Println("文件被创建:", event.Name)
              }
              
              // 文件权限被改变
              if event.Op&fsnotify.Chmod == fsnotify.Chmod {
                  fmt.Println("文件权限被改变:", event.Name)
              }
              
          case err, ok := <-watcher.Errors:
              if !ok {
                  return
              }
              fmt.Println("监控错误:", err)
          }
      }
  }()
  
  // 保持程序运行
  fmt.Println("开始监控文件变化，按Ctrl+C退出...")
  select {}
  `)
  }
  ```

### 10. 文件错误处理和最佳实践
- **常见错误类型**：
  - 文件不存在（os.ErrNotExist）
  - 权限不足（os.ErrPermission）
  - 路径不存在（os.ErrNotExist）
  - 文件已存在
  - 磁盘空间不足
- **错误处理方法**：
  - 使用os.IsNotExist()检查文件是否存在
  - 使用os.IsPermission()检查权限错误
  - 使用自定义错误类型处理特定错误
- **最佳实践**：
  - 始终检查并处理文件操作错误
  - 使用defer确保文件被关闭
  - 对于大型文件使用分块读写
  - 使用带缓冲的I/O提高性能
  - 文件路径使用filepath包处理跨平台兼容性
  - 实现原子写入避免部分写入问题
- **快速示例**：
  ```go
  // 文件错误处理最佳实践
  func fileErrorHandling() {
      // 检查文件是否存在
      checkFileExists("example.txt")
      
      // 安全读取文件
      content, err := safeReadFile("example.txt")
      if err != nil {
          fmt.Printf("安全读取失败: %v\n", err)
      } else {
          fmt.Printf("安全读取成功，内容长度: %d 字节\n", len(content))
      }
      
      // 安全写入文件（带原子操作）
      err = safeWriteFile("safe_output.txt", []byte("这是安全写入的内容\n"))
      if err != nil {
          fmt.Printf("安全写入失败: %v\n", err)
      } else {
          fmt.Println("安全写入成功")
      }
      
      // 跨平台文件路径处理
      crossPlatformPathExample()
  }
  
  // 检查文件是否存在
  func checkFileExists(filename string) {
      _, err := os.Stat(filename)
      if os.IsNotExist(err) {
          fmt.Printf("文件 %s 不存在\n", filename)
      } else if os.IsPermission(err) {
          fmt.Printf("没有权限访问文件 %s\n", filename)
      } else if err != nil {
          fmt.Printf("检查文件错误: %v\n", err)
      } else {
          fmt.Printf("文件 %s 存在\n", filename)
      }
  }
  
  // 安全读取文件
  func safeReadFile(filename string) ([]byte, error) {
      // 检查文件大小，避免读取过大文件
      info, err := os.Stat(filename)
      if err != nil {
          return nil, fmt.Errorf("获取文件信息错误: %w", err)
      }
      
      // 检查文件大小（例如限制为10MB）
      const maxSize = 10 * 1024 * 1024
      if info.Size() > maxSize {
          return nil, fmt.Errorf("文件过大（%d > %d字节）", info.Size(), maxSize)
      }
      
      // 检查是否为常规文件
      if !info.Mode().IsRegular() {
          return nil, fmt.Errorf("%s 不是常规文件", filename)
      }
      
      // 读取文件内容
      content, err := os.ReadFile(filename)
      if err != nil {
          return nil, fmt.Errorf("读取文件错误: %w", err)
      }
      
      return content, nil
  }
  
  // 安全写入文件（带原子操作）
  func safeWriteFile(filename string, data []byte) error {
      // 创建临时文件
      dir := filepath.Dir(filename)
      if dir == "" {
          dir = "."
      }
      
      tempFile, err := os.CreateTemp(dir, ".tmp_")
      if err != nil {
          return fmt.Errorf("创建临时文件错误: %w", err)
      }
      
      tempPath := tempFile.Name()
      
      // 确保临时文件被删除（如果操作失败）
      defer func() {
          tempFile.Close()
          if err != nil {
              os.Remove(tempPath)
          }
      }()
      
      // 写入数据
      _, err = tempFile.Write(data)
      if err != nil {
          return fmt.Errorf("写入临时文件错误: %w", err)
      }
      
      // 确保数据刷新到磁盘
      err = tempFile.Sync()
      if err != nil {
          return fmt.Errorf("同步数据错误: %w", err)
      }
      
      // 关闭临时文件
      err = tempFile.Close()
      if err != nil {
          return fmt.Errorf("关闭临时文件错误: %w", err)
      }
      
      // 原子性替换原文件
      err = os.Rename(tempPath, filename)
      if err != nil {
          return fmt.Errorf("替换文件错误: %w", err)
      }
      
      return nil
  }
  
  // 跨平台文件路径处理
  func crossPlatformPathExample() {
      // 使用filepath.Join构建跨平台路径
      path1 := filepath.Join("dir", "subdir", "file.txt")
      fmt.Printf("跨平台路径1: %s\n", path1)
      
      // 获取文件扩展名
      ext := filepath.Ext("document.pdf")
      fmt.Printf("文件扩展名: %s\n", ext)
      
      // 获取文件名（不含路径）
      name := filepath.Base("path/to/file.txt")
      fmt.Printf("文件名: %s\n", name)
      
      // 获取目录名
      dir := filepath.Dir("path/to/file.txt")
      fmt.Printf("目录名: %s\n", dir)
      
      // 清理路径（规范化）
      cleaned := filepath.Clean("path/../to/file.txt")
      fmt.Printf("清理后的路径: %s\n", cleaned)
      
      // 判断是否为绝对路径
      isAbs := filepath.IsAbs("/usr/local/bin")
      fmt.Printf("是否为绝对路径: %v\n", isAbs)
  }
  ```

## 常见面试问题

1. **Go语言中文件操作的核心包有哪些？各自的作用是什么？**
   - `os`：提供基础的操作系统功能，包括文件打开、关闭、创建、删除等
   - `io`：提供基本的I/O接口和工具函数
   - `bufio`：提供带缓冲的I/O操作，提高读写效率
   - `ioutil`：提供方便的I/O工具函数（Go 1.16+中大部分已移至os包）
   - `path/filepath`：提供跨平台的文件路径操作

2. **defer在文件操作中的作用是什么？为什么重要？**
   - defer确保文件在函数结束时被关闭，无论函数是正常返回还是发生panic
   - 防止资源泄露，确保文件描述符被正确释放
   - 避免因忘记关闭文件而导致的文件锁问题或系统资源耗尽

3. **如何安全地读取和写入文件？**
   - 始终检查并处理所有文件操作可能返回的错误
   - 使用defer确保文件被关闭
   - 对于大型文件，使用分块读写而不是一次性读取整个文件
   - 实现原子写入（先写入临时文件，再重命名）避免部分写入问题
   - 检查文件大小限制，防止读取过大文件导致内存耗尽

4. **Go 1.16版本中文件I/O的主要变化是什么？**
   - `ioutil`包中的大部分函数被移至`os`和`io`包中
   - `os.ReadFile()`和`os.WriteFile()`替代了`ioutil.ReadFile()`和`ioutil.WriteFile()`
   - 新增了`os.CreateTemp()`和`os.MkdirTemp()`函数用于创建临时文件和目录
   - 这些变化使得API更加一致，更容易理解

5. **带缓冲的I/O和不带缓冲的I/O有什么区别？什么时候应该使用带缓冲的I/O？**
   - 带缓冲的I/O使用内存缓冲区减少系统调用次数，提高性能
   - 不带缓冲的I/O每次读写都直接调用系统调用
   - 对于频繁的小数据量读写，应使用带缓冲的I/O（bufio包）
   - 对于一次性的大量数据读写，直接使用os包可能更简单高效

6. **如何实现文件的原子性写入？为什么需要原子性写入？**
   - 实现方式：先写入临时文件，然后使用os.Rename()原子性地重命名临时文件为目标文件
   - 原因：避免因程序崩溃或系统故障导致文件内容被部分写入，保持文件一致性
   - 确保即使在写入过程中发生问题，原文件也不会被损坏

7. **Go语言中如何处理文件路径的跨平台兼容性？**
   - 使用`path/filepath`包而不是`path`包
   - 使用`filepath.Join()`构建路径，自动处理不同操作系统的路径分隔符
   - 使用`filepath.Clean()`规范化路径
   - 使用`filepath.Ext()`、`filepath.Base()`等函数获取路径组件
   - 避免硬编码路径分隔符（如'/'或'\'）

8. **如何监控文件或目录的变化？**
   - 简单方法：定期轮询检查文件的修改时间或大小
   - 高效方法：使用操作系统的文件系统通知机制
   - 第三方库：可以使用`github.com/fsnotify/fsnotify`等库实现跨平台的文件监控
   - 应用场景：配置文件热重载、日志文件监控、实时文件同步等

9. **文件权限模式（如0644）是什么意思？如何设置文件权限？**
   - 0644是Unix风格的权限模式，使用八进制表示
   - 第一位0表示八进制前缀
   - 第二位6表示文件所有者权限（读4+写2=6）
   - 第三位4表示同组用户权限（读4）
   - 第四位4表示其他用户权限（读4）
   - 在Go中，创建文件时可以通过os.OpenFile()或os.Create()的第三个参数设置权限
   - Windows系统会忽略这些权限位，但仍需提供有效值

10. **如何处理大文件的读写？需要注意什么？**
    - 使用分块读写，每次读写固定大小的数据
    - 避免一次性将整个文件加载到内存中
    - 使用bufio包提高读写效率
    - 考虑使用io.Reader和io.Writer接口进行流式处理
    - 注意内存使用和性能平衡，选择合适的缓冲区大小

## 最佳实践

1. **错误处理**：
   - 始终检查并处理所有文件操作可能返回的错误
   - 使用有意义的错误消息，考虑使用错误包装（fmt.Errorf("...: %w", err)）
   - 区分不同类型的错误（如文件不存在、权限不足）

2. **资源管理**：
   - 使用defer确保文件在函数退出时被关闭
   - 按照"先获取资源，后defer释放"的模式编写代码
   - 注意defer的执行顺序（后进先出）

3. **性能优化**：
   - 对于频繁的小数据量读写，使用bufio包提供的缓冲I/O
   - 对于大文件，使用分块读写避免内存问题
   - 选择合适的缓冲区大小（通常4KB-64KB）
   - 对于需要频繁访问的文件，考虑使用内存缓存

4. **文件操作安全性**：
   - 实现原子写入避免部分写入问题
   - 对用户提供的文件路径进行验证，防止路径遍历攻击
   - 设置文件大小限制，防止读取过大文件导致DoS攻击
   - 避免在多线程环境中同时修改同一文件，使用适当的同步机制

5. **跨平台兼容性**：
   - 使用filepath包处理文件路径
   - 避免硬编码平台特定的路径分隔符
   - 注意不同操作系统的文件命名限制和特殊字符
   - 测试在不同操作系统上的行为

6. **代码组织**：
   - 将复杂的文件操作封装成函数
   - 遵循单一职责原则，每个函数只负责一个文件操作任务
   - 为文件操作函数添加清晰的注释
   - 考虑使用接口使文件操作可测试

7. **日志和调试**：
   - 在关键文件操作点添加日志
   - 记录文件操作的开始和结束，以及任何错误
   - 对于调试，考虑记录文件路径、大小、操作类型等信息

8. **特殊情况处理**：
   - 处理大文件、空文件、只读文件等特殊情况
   - 考虑文件锁定机制处理并发访问
   - 实现适当的超时机制，避免长时间阻塞

## 快速入门提示

- 熟悉os、io、bufio等核心包的基本API
- 掌握文件打开、关闭、读写的基本操作
- 理解defer在资源管理中的重要性
- 学习如何处理常见的文件操作错误
- 了解带缓冲I/O和不带缓冲I/O的区别
- 掌握文件路径的跨平台处理方法
- 学习如何实现原子写入确保数据一致性
- 理解文件权限和模式的含义
- 熟悉临时文件的创建和管理
- 了解大文件处理的最佳实践