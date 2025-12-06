# Python文件I/O(File Input/Output)知识点

## 核心概念速查

### 1. 文件基础操作
- **打开文件**：
  ```python
  # 基本语法
  file = open('filename.txt', 'mode')
  
  # 示例：以只读模式打开
  file = open('example.txt', 'r')
  
  # 示例：以写入模式打开（会覆盖原文件）
  file = open('example.txt', 'w')
  
  # 示例：以追加模式打开
  file = open('example.txt', 'a')
  ```
- **关闭文件**：
  ```python
  # 手动关闭文件
  file.close()
  
  # 使用上下文管理器（推荐，自动关闭文件）
  with open('example.txt', 'r') as file:
      # 操作文件
      content = file.read()
  # 退出with块后自动关闭文件
  ```
- **文件对象属性**：
  ```python
  with open('example.txt', 'r') as file:
      print(f"文件名: {file.name}")
      print(f"文件模式: {file.mode}")
      print(f"文件是否关闭: {file.closed}")
      print(f"缓冲区大小: {file.buffer}")
  ```
- **文件位置操作**：
  ```python
  with open('example.txt', 'r') as file:
      # 获取当前位置
      pos = file.tell()
      print(f"当前位置: {pos}")
      
      # 移动到指定位置
      file.seek(10)  # 移动到第10个字节处
      
      # 移动到文件开头
      file.seek(0)
      
      # 移动到文件末尾
      file.seek(0, 2)
  ```

### 2. 文件读取操作
- **读取整个文件**：
  ```python
  # 读取整个文件为字符串
  with open('example.txt', 'r') as file:
      content = file.read()
      print(content)
  ```
- **按行读取**：
  ```python
  # 逐行读取（方式1）
  with open('example.txt', 'r') as file:
      for line in file:
          print(line.strip())  # strip()去除换行符和空白字符
  
  # 逐行读取（方式2）
  with open('example.txt', 'r') as file:
      lines = file.readlines()  # 返回行列表，每行包含换行符
      for line in lines:
          print(line.strip())
  
  # 读取一行
  with open('example.txt', 'r') as file:
      first_line = file.readline()
      second_line = file.readline()
  ```
- **指定字节数读取**：
  ```python
  with open('example.txt', 'r') as file:
      chunk1 = file.read(100)  # 读取前100个字符
      chunk2 = file.read(100)  # 读取接下来的100个字符
  ```
- **二进制文件读取**：
  ```python
  with open('image.jpg', 'rb') as file:
      binary_data = file.read()
      print(f"读取了 {len(binary_data)} 字节")
  ```
- **大文件读取技巧**：
  ```python
  # 分块读取大文件
  def read_large_file(file_path, chunk_size=1024*1024):  # 1MB块
      with open(file_path, 'r') as file:
          while True:
              chunk = file.read(chunk_size)
              if not chunk:
                  break
              yield chunk
  
  # 使用生成器读取大文件
  for chunk in read_large_file('large_file.txt'):
      process_chunk(chunk)
  ```

### 3. 文件写入操作
- **基本写入**：
  ```python
  # 写入字符串
  with open('output.txt', 'w') as file:
      file.write('Hello, World!\n')
      file.write('Python文件I/O示例\n')
  ```
- **写入多行**：
  ```python
  # 写入行列表
  lines = ['第一行\n', '第二行\n', '第三行\n']
  with open('output.txt', 'w') as file:
      file.writelines(lines)
  
  # 或者使用循环写入
  with open('output.txt', 'w') as file:
      for line in lines:
          file.write(line)
  ```
- **追加写入**：
  ```python
  with open('output.txt', 'a') as file:
      file.write('这是追加的内容\n')
  ```
- **二进制文件写入**：
  ```python
  binary_data = b'\x48\x65\x6c\x6c\x6f'  # "Hello"的ASCII码
  with open('binary.bin', 'wb') as file:
      file.write(binary_data)
  ```
- **格式化写入**：
  ```python
  name = '张三'
  age = 30
  
  with open('profile.txt', 'w', encoding='utf-8') as file:
      # 使用f-string（Python 3.6+）
      file.write(f'姓名: {name}\n')
      file.write(f'年龄: {age}\n')
      
      # 使用format方法
      file.write('姓名: {}\n'.format(name))
      file.write('年龄: {}\n'.format(age))
  ```

### 4. 文件模式详解
- **基础模式**：
  - `'r'`：只读模式（默认）
  - `'w'`：写入模式（文件不存在则创建，存在则覆盖）
  - `'x'`：独占创建模式（文件已存在则抛出FileExistsError）
  - `'a'`：追加模式（文件不存在则创建，存在则追加）
  - `'b'`：二进制模式（与其他模式组合使用，如'rb'、'wb'）
  - `'t'`：文本模式（默认，与其他模式组合使用，如'rt'、'wt'）
  - `'+'`：读写模式（与其他模式组合使用，如'r+'、'w+'）
- **常用组合模式**：
  - `'r'` 或 `'rt'`：只读文本模式
  - `'w'` 或 `'wt'`：写入文本模式
  - `'a'` 或 `'at'`：追加文本模式
  - `'rb'`：只读二进制模式
  - `'wb'`：写入二进制模式
  - `'ab'`：追加二进制模式
  - `'r+'`：读写模式（从文件开头读取和写入）
  - `'w+'`：读写模式（覆盖现有文件）
  - `'a+'`：读写模式（从文件末尾追加，但可以读取整个文件）
- **模式使用示例**：
  ```python
  # 只读模式（默认）
  with open('example.txt', 'r') as f:
      content = f.read()
  
  # 写入模式（覆盖现有文件）
  with open('example.txt', 'w') as f:
      f.write('新内容')
  
  # 独占创建模式
  try:
      with open('new_file.txt', 'x') as f:
          f.write('这是一个新文件')
  except FileExistsError:
      print('文件已存在')
  
  # 读写模式
  with open('example.txt', 'r+') as f:
      content = f.read()
      f.seek(0)
      f.write('修改后的' + content)
  ```

### 5. 上下文管理器（with语句）
- **基本用法**：
  ```python
  # 使用with语句自动管理文件关闭
  with open('example.txt', 'r') as file:
      content = file.read()
  # 这里file已经自动关闭
  ```
- **嵌套上下文管理器**：
  ```python
  # 同时打开多个文件
  with open('input.txt', 'r') as infile, open('output.txt', 'w') as outfile:
      for line in infile:
          outfile.write(line)
  ```
- **自定义上下文管理器**：
  ```python
  # 使用类实现上下文管理器
  class ManagedFile:
      def __init__(self, filename, mode):
          self.filename = filename
          self.mode = mode
      
      def __enter__(self):
          self.file = open(self.filename, self.mode)
          return self.file
      
      def __exit__(self, exc_type, exc_val, exc_tb):
          if self.file:
              self.file.close()
          # 处理异常
          if exc_type is not None:
              print(f"发生异常: {exc_val}")
          # 返回True表示异常已处理，不会传播
          return False  # 不处理异常，让它传播
  
  # 使用自定义上下文管理器
  with ManagedFile('example.txt', 'r') as file:
      content = file.read()
  ```
- **使用contextlib**：
  ```python
  import contextlib
  
  # 使用contextmanager装饰器创建上下文管理器
  @contextlib.contextmanager
  def managed_file(filename, mode):
      try:
          file = open(filename, mode)
          yield file  # 返回文件对象给with语句
      finally:
          file.close()
  
  # 使用装饰器创建的上下文管理器
  with managed_file('example.txt', 'r') as file:
      content = file.read()
  ```

### 6. 文件编码处理
- **指定编码打开文件**：
  ```python
  # 指定UTF-8编码打开文件
  with open('example.txt', 'r', encoding='utf-8') as file:
      content = file.read()
  
  # 写入UTF-8编码的文件
  with open('example.txt', 'w', encoding='utf-8') as file:
      file.write('包含中文的内容')
  ```
- **常见编码格式**：
  - `'utf-8'`：最常用的多字节编码，支持几乎所有字符
  - `'gbk'`：中文编码标准，Windows系统常见
  - `'latin-1'`：ISO-8859-1，西欧字符编码
  - `'ascii'`：仅支持ASCII字符集
- **编码错误处理**：
  ```python
  # 忽略编码错误
  with open('example.txt', 'r', encoding='utf-8', errors='ignore') as file:
      content = file.read()
  
  # 替换错误字符
  with open('example.txt', 'r', encoding='utf-8', errors='replace') as file:
      content = file.read()
  
  # 严格模式（默认，遇到错误会抛出异常）
  with open('example.txt', 'r', encoding='utf-8', errors='strict') as file:
      content = file.read()
  ```
- **检测文件编码**：
  ```python
  # 使用chardet库检测编码（需要安装）
  import chardet
  
  with open('unknown_encoding.txt', 'rb') as file:
      raw_data = file.read()
      result = chardet.detect(raw_data)
      encoding = result['encoding']
      confidence = result['confidence']
      print(f"检测到编码: {encoding}, 置信度: {confidence:.2f}")
  
      # 使用检测到的编码重新读取文件
      text = raw_data.decode(encoding)
  ```

### 7. 文件路径操作
- **os.path模块**：
  ```python
  import os
  
  # 获取文件所在目录
  file_path = 'data/example.txt'
  dir_path = os.path.dirname(file_path)
  
  # 获取文件名（包含扩展名）
  filename = os.path.basename(file_path)
  
  # 分离文件名和扩展名
  name, ext = os.path.splitext(filename)
  
  # 检查路径是否存在
  exists = os.path.exists(file_path)
  
  # 检查是否为文件
  is_file = os.path.isfile(file_path)
  
  # 检查是否为目录
  is_dir = os.path.isdir(dir_path)
  
  # 获取绝对路径
  absolute_path = os.path.abspath(file_path)
  
  # 连接路径
  new_path = os.path.join('data', 'output', 'result.txt')
  
  # 获取文件大小（字节）
  file_size = os.path.getsize(file_path)
  
  # 获取文件修改时间
  mtime = os.path.getmtime(file_path)
  from datetime import datetime
  modify_time = datetime.fromtimestamp(mtime)
  ```
- **pathlib模块（Python 3.4+）**：
  ```python
  from pathlib import Path
  
  # 创建Path对象
  file_path = Path('data/example.txt')
  
  # 获取文件所在目录
  dir_path = file_path.parent
  
  # 获取文件名（包含扩展名）
  filename = file_path.name
  
  # 获取文件名（不包含扩展名）
  stem = file_path.stem
  
  # 获取扩展名
  suffix = file_path.suffix
  
  # 检查路径是否存在
  exists = file_path.exists()
  
  # 检查是否为文件
  is_file = file_path.is_file()
  
  # 检查是否为目录
  is_dir = file_path.is_dir()
  
  # 获取绝对路径
  absolute_path = file_path.resolve()
  
  # 连接路径
  new_path = Path('data') / 'output' / 'result.txt'
  
  # 获取文件大小（字节）
  file_size = file_path.stat().st_size
  
  # 获取文件修改时间
  mtime = file_path.stat().st_mtime
  from datetime import datetime
  modify_time = datetime.fromtimestamp(mtime)
  
  # 使用Path打开文件
  with file_path.open('r') as file:
      content = file.read()
  ```

### 8. 文件和目录操作
- **创建目录**：
  ```python
  import os
  
  # 创建单个目录
  os.mkdir('new_folder')
  
  # 创建多级目录
  os.makedirs('new_folder/subfolder', exist_ok=True)
  ```
- **列出目录内容**：
  ```python
  import os
  
  # 列出目录中的所有文件和子目录
  items = os.listdir('folder')
  
  # 过滤只列出文件
  files = [item for item in os.listdir('folder') if os.path.isfile(os.path.join('folder', item))]
  
  # 过滤只列出目录
  dirs = [item for item in os.listdir('folder') if os.path.isdir(os.path.join('folder', item))]
  
  # 使用glob模式匹配
  import glob
  py_files = glob.glob('folder/*.py')  # 匹配所有.py文件
  all_py_files = glob.glob('folder/**/*.py', recursive=True)  # 递归匹配所有.py文件
  ```
- **删除文件和目录**：
  ```python
  import os
  
  # 删除文件
  os.remove('file_to_delete.txt')
  
  # 删除空目录
  os.rmdir('empty_folder')
  
  # 递归删除目录及其内容
  import shutil
  shutil.rmtree('folder_to_delete')
  ```
- **复制文件和目录**：
  ```python
  import shutil
  
  # 复制文件
  shutil.copy('source.txt', 'destination.txt')
  shutil.copy2('source.txt', 'destination.txt')  # 保留元数据
  
  # 复制目录
  shutil.copytree('source_folder', 'destination_folder')
  ```
- **移动和重命名**：
  ```python
  import os
  import shutil
  
  # 重命名文件
  os.rename('old_name.txt', 'new_name.txt')
  
  # 移动文件
  shutil.move('source.txt', 'destination_folder/')
  
  # 移动目录
  shutil.move('source_folder', 'new_location/')
  ```

### 9. 临时文件和目录
- **创建临时文件**：
  ```python
  import tempfile
  
  # 创建临时文件（自动关闭和删除）
  with tempfile.NamedTemporaryFile(mode='w+', delete=False) as tmp_file:
      tmp_file.write('临时文件内容')
      tmp_path = tmp_file.name  # 获取临时文件路径
      print(f"临时文件路径: {tmp_path}")
  
  # 不使用delete=False时，退出with块后文件会自动删除
  with tempfile.NamedTemporaryFile(mode='w+') as tmp_file:
      tmp_file.write('另一个临时文件')
      tmp_file.flush()  # 确保内容写入
      # 在这里可以读取和使用临时文件
  # 退出with块后，文件自动关闭和删除
  ```
- **创建临时目录**：
  ```python
  import tempfile
  import os
  
  # 创建临时目录
  with tempfile.TemporaryDirectory() as tmp_dir:
      print(f"临时目录: {tmp_dir}")
      # 在临时目录中创建文件
      tmp_file_path = os.path.join(tmp_dir, 'temp_file.txt')
      with open(tmp_file_path, 'w') as f:
          f.write('临时目录中的文件')
  # 退出with块后，临时目录及其内容自动删除
  ```
- **使用tempfile的其他功能**：
  ```python
  import tempfile
  
  # 获取系统临时目录
  temp_dir = tempfile.gettempdir()
  print(f"系统临时目录: {temp_dir}")
  
  # 创建临时文件（低级API）
  fd, path = tempfile.mkstemp(suffix='.txt', prefix='tmp_')
  try:
      with os.fdopen(fd, 'w') as f:
          f.write('使用mkstemp创建的临时文件')
      print(f"mkstemp创建的临时文件: {path}")
  finally:
      # 需要手动删除
      try:
          os.unlink(path)
      except:
          pass
  
  # 创建临时目录（低级API）
  dir_path = tempfile.mkdtemp()
  try:
      print(f"mkdtemp创建的临时目录: {dir_path}")
  finally:
      # 需要手动删除
      try:
          shutil.rmtree(dir_path)
      except:
          pass
  ```

### 10. 高级文件操作
- **内存映射文件**：
  ```python
  import mmap
  
  # 内存映射文件（二进制模式）
  with open('large_file.bin', 'r+b') as f:
      # 创建内存映射
      with mmap.mmap(f.fileno(), 0) as mm:
          # 像操作字节串一样操作文件
          print(mm[0:100])  # 读取前100个字节
          mm[0:5] = b'HELLO'  # 修改前5个字节
          # 查找内容
          position = mm.find(b'search_string')
  
  # 内存映射文件（文本模式）
  with open('text_file.txt', 'r+', encoding='utf-8') as f:
      with mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_WRITE) as mm:
          # 需要编码和解码
          content = mm.read().decode('utf-8')
          mm.seek(0)
          mm.write('修改后的内容'.encode('utf-8'))
          mm.truncate()  # 截断文件到当前位置
  ```
- **文件锁**：
  ```python
  import fcntl
  import os
  
  # 对文件加锁（Linux/Unix系统）
  with open('locked_file.txt', 'r+') as f:
      try:
          # 尝试获取独占锁
          fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)  # LOCK_NB表示非阻塞
          print("获取到文件锁")
          # 执行文件操作
          f.write("锁定状态下写入")
          # 释放锁
          fcntl.flock(f, fcntl.LOCK_UN)
      except BlockingIOError:
          print("无法获取文件锁，文件已被锁定")
  
  # Windows系统文件锁（使用msvcrt模块）
  try:
      import msvcrt
      with open('locked_file.txt', 'r+') as f:
          try:
              msvcrt.locking(f.fileno(), msvcrt.LK_LOCK, 1)  # 锁定1个字节
              print("Windows下获取到文件锁")
              # 执行文件操作
              f.write("Windows锁定状态下写入")
              msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)  # 解锁
          except IOError:
              print("Windows下无法获取文件锁")
  except ImportError:
      print("msvcrt模块不可用（非Windows系统）")
  ```
- **文件监控**：
  ```python
  # 使用watchdog库监控文件变化（需要安装）
  from watchdog.observers import Observer
  from watchdog.events import FileSystemEventHandler
  import time
  
  class FileChangeHandler(FileSystemEventHandler):
      def on_modified(self, event):
          if not event.is_directory:
              print(f"文件被修改: {event.src_path}")
      
      def on_created(self, event):
          if not event.is_directory:
              print(f"文件被创建: {event.src_path}")
      
      def on_deleted(self, event):
          if not event.is_directory:
              print(f"文件被删除: {event.src_path}")
  
  # 启动文件监控
  path = '.'  # 监控当前目录
  event_handler = FileChangeHandler()
  observer = Observer()
  observer.schedule(event_handler, path, recursive=True)
  observer.start()
  
  try:
      while True:
          time.sleep(1)
  except KeyboardInterrupt:
      observer.stop()
  observer.join()
  ```
- **文件压缩和解压缩**：
  ```python
  import zipfile
  import tarfile
  import gzip
  import shutil
  
  # ZIP文件操作
  # 创建ZIP文件
  with zipfile.ZipFile('archive.zip', 'w', zipfile.ZIP_DEFLATED) as zipf:
      zipf.write('file1.txt')
      zipf.write('file2.txt', 'renamed_file2.txt')  # 重命名添加到ZIP
      zipf.writestr('new_file.txt', '这是在ZIP中创建的新文件')  # 直接写入内容
  
  # 读取ZIP文件
  with zipfile.ZipFile('archive.zip', 'r') as zipf:
      # 列出ZIP中的文件
      print(zipf.namelist())
      # 读取特定文件
      with zipf.open('file1.txt') as f:
          content = f.read().decode('utf-8')
      # 解压所有文件
      zipf.extractall('extracted_folder')
      # 解压特定文件
      zipf.extract('file1.txt', 'extracted_file')
  
  # TAR文件操作
  # 创建TAR文件
  with tarfile.open('archive.tar', 'w') as tarf:
      tarf.add('file1.txt')
      tarf.add('folder', arcname='renamed_folder')
  
  # 创建压缩的TAR文件（gz格式）
  with tarfile.open('archive.tar.gz', 'w:gz') as tarf:
      tarf.add('file1.txt')
  
  # 读取TAR文件
  with tarfile.open('archive.tar', 'r') as tarf:
      # 列出TAR中的文件
      for member in tarf.getmembers():
          print(member.name)
      # 解压所有文件
      tarf.extractall('extracted_tar')
  
  # 单独GZIP文件
  # 压缩文件
  with open('file.txt', 'rb') as f_in:
      with gzip.open('file.txt.gz', 'wb') as f_out:
          shutil.copyfileobj(f_in, f_out)
  
  # 解压文件
  with gzip.open('file.txt.gz', 'rb') as f_in:
      with open('decompressed.txt', 'wb') as f_out:
          shutil.copyfileobj(f_in, f_out)
  ```

## 常见面试问题

1. **Python中打开文件有哪几种模式？各有什么区别？**
   - 基础模式：r（只读）、w（写入，覆盖）、x（独占创建）、a（追加）
   - 二进制模式：b（与其他模式组合，如rb、wb）
   - 文本模式：t（默认，与其他模式组合，如rt、wt）
   - 读写模式：+（与其他模式组合，如r+、w+）
   - 区别在于操作权限（读/写/追加）、文件存在时的行为（覆盖/追加/报错）、以及处理的数据类型（文本/二进制）

2. **什么是上下文管理器？在文件操作中使用上下文管理器有什么好处？**
   - 上下文管理器是实现了`__enter__`和`__exit__`方法的对象，或者使用`@contextmanager`装饰器创建的生成器函数
   - 在文件操作中，使用上下文管理器（with语句）的好处：
     - 自动关闭文件，避免资源泄露
     - 即使发生异常也能确保文件正确关闭
     - 代码更简洁、更可读
     - 防止忘记手动调用close()方法

3. **如何高效地处理大文件？**
   - 分块读取：使用固定大小的缓冲区逐块读取文件
   - 使用生成器：创建生成器函数逐块处理文件内容
   - 内存映射：对于二进制文件，可以使用mmap模块进行内存映射
   - 避免一次性将整个文件加载到内存中
   - 示例代码：
     ```python
     def process_large_file(file_path, chunk_size=1024*1024):
         with open(file_path, 'r') as file:
             while True:
                 chunk = file.read(chunk_size)
                 if not chunk:
                     break
                 # 处理chunk
                 yield chunk
     ```

4. **Python中处理文件编码有哪些注意事项？**
   - 明确指定文件编码，尤其是处理非ASCII字符时
   - 常用的编码格式：utf-8（推荐）、gbk（中文Windows）、latin-1等
   - 处理编码错误时，可以使用errors参数指定错误处理策略：'strict'（默认）、'ignore'、'replace'等
   - 读取文本文件时，Python 3默认使用UTF-8编码，但最好明确指定
   - 二进制文件（如图片、音频）应该使用二进制模式（'rb'/'wb'）打开，不需要指定编码

5. **os.path和pathlib模块有什么区别？各有什么优缺点？**
   - os.path：传统的路径操作模块，使用函数式API
     - 优点：历史悠久，兼容性好
     - 缺点：需要手动处理路径分隔符，代码较冗长
   - pathlib：Python 3.4+引入的面向对象路径库
     - 优点：面向对象API，链式调用，自动处理不同操作系统的路径分隔符，更直观
     - 缺点：较新的API，需要Python 3.4+
   - 推荐在Python 3.4+中使用pathlib，代码更简洁、更易读

6. **如何安全地删除一个文件？**
   - 先检查文件是否存在
   - 使用try-except捕获可能的异常
   - 不要使用不安全的方式如os.system('rm file')
   - 示例代码：
     ```python
     import os
     
     def safe_delete(file_path):
         try:
             if os.path.exists(file_path) and os.path.isfile(file_path):
                 os.remove(file_path)
                 return True
             else:
                 print(f"文件不存在或不是文件: {file_path}")
                 return False
         except Exception as e:
             print(f"删除文件时出错: {e}")
             return False
     ```

7. **什么是文件指针？如何操作文件指针？**
   - 文件指针是指向文件中当前读写位置的标记
   - 在文本模式下，文件指针以字符为单位移动；在二进制模式下，以字节为单位移动
   - 操作文件指针的方法：
     - `tell()`：返回当前文件指针位置
     - `seek(offset, whence=0)`：移动文件指针
       - whence=0：从文件开头开始（默认）
       - whence=1：从当前位置开始
       - whence=2：从文件末尾开始

8. **Python中如何监控文件变化？**
   - 使用第三方库如watchdog来监控文件系统事件
   - 实现自定义的事件处理器来响应文件变化（创建、修改、删除等）
   - 定期检查文件的修改时间或大小来检测变化（简单但效率较低的方法）

9. **如何处理文件锁定？Python中有哪些实现方式？**
   - 文件锁定用于防止多个进程同时修改同一个文件
   - Linux/Unix系统：使用fcntl模块
   - Windows系统：使用msvcrt模块
   - 也可以使用第三方库如portalocker提供跨平台的文件锁定功能
   - 实现方式包括：
     - 独占锁（写入时锁定）
     - 共享锁（读取时锁定）
     - 阻塞锁和非阻塞锁

10. **临时文件和目录有什么作用？如何在Python中创建和使用它们？**
    - 临时文件和目录用于存储临时数据，通常在程序结束后自动清理
    - 使用tempfile模块创建临时文件和目录
    - 创建临时文件：NamedTemporaryFile()、mkstemp()
    - 创建临时目录：TemporaryDirectory()、mkdtemp()
    - 使用with语句可以确保临时文件和目录在使用后自动清理
    - 临时文件对于处理敏感数据、避免磁盘空间占用、测试等场景很有用

## 最佳实践

1. **始终使用上下文管理器（with语句）打开文件**：
   - 自动处理文件关闭，避免资源泄露
   - 即使发生异常也能确保文件正确关闭
   - 示例：`with open('file.txt', 'r') as f: ...`

2. **明确指定文件编码**：
   - 尤其是处理文本文件时，指定编码可以避免编码问题
   - 示例：`with open('file.txt', 'r', encoding='utf-8') as f: ...`

3. **错误处理和异常捕获**：
   - 使用try-except捕获文件操作可能的异常
   - 常见异常：FileNotFoundError、PermissionError、IOError等
   - 示例：
     ```python
     try:
         with open('file.txt', 'r') as f:
             content = f.read()
     except FileNotFoundError:
         print("文件不存在")
     except PermissionError:
         print("没有权限访问文件")
     except Exception as e:
         print(f"发生错误: {e}")
     ```

4. **处理大文件时分块读写**：
   - 避免一次性将整个文件加载到内存
   - 使用固定大小的缓冲区逐块处理
   - 使用生成器函数实现懒加载

5. **路径操作使用pathlib（Python 3.4+）**：
   - 面向对象的API更直观、更易读
   - 自动处理不同操作系统的路径分隔符
   - 提供丰富的路径操作方法

6. **文件读写后的刷新操作**：
   - 在写入重要数据后调用flush()确保数据写入磁盘
   - 示例：
     ```python
     with open('file.txt', 'w') as f:
         f.write('重要数据')
         f.flush()  # 立即写入磁盘
         # 继续其他操作
     ```

7. **使用二进制模式处理非文本文件**：
   - 图片、音频、视频等二进制文件必须使用二进制模式（'rb'/'wb'）
   - 避免在二进制文件上使用文本模式，可能导致数据损坏

8. **清理临时文件和目录**：
   - 确保临时文件在使用后被正确清理
   - 使用with语句和tempfile模块的上下文管理器功能

9. **使用适当的文件模式**：
   - 根据需求选择合适的文件模式
   - 写入前考虑是否需要保留原文件（使用'a'而不是'w'）
   - 创建新文件时考虑是否允许覆盖现有文件（使用'x'而不是'w'）

10. **记录文件操作的日志**：
    - 在重要的文件操作中添加日志记录
    - 记录操作类型、文件路径、操作结果等信息
    - 便于调试和问题排查

## 快速入门提示

- 始终使用`with`语句打开文件，这是Python文件操作的最佳实践
- 文件操作完成后，即使使用了`with`语句，也要注意不要保留对已关闭文件对象的引用
- 处理文本文件时，始终指定编码参数，推荐使用UTF-8编码
- 读取大文件时使用分块读取，每次读取固定大小的内容
- 使用`os.path.exists()`或`pathlib.Path.exists()`检查文件是否存在
- 使用`try-except`块捕获文件操作中可能出现的异常
- 二进制文件操作使用'rb'/'wb'模式，文本文件使用'r'/'w'/'a'等模式
- 在Python 3中，`open()`函数的返回值是一个TextIOWrapper对象（文本模式）或BufferedReader/BufferedWriter对象（二进制模式）
- 了解不同操作系统的路径分隔符差异，使用`os.path.join()`或`pathlib.Path`处理路径
- 文件读写是I/O操作，通常比内存操作慢，在性能敏感的应用中要注意优化