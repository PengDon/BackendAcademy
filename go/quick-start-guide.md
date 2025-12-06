# Go快速入门与API速查表

## 快速入门示例

### 基础语法示例

```go
package main

import (
	"fmt"
	"strings"
)

// 主函数
func main() {
	// 变量声明与初始化
	var age int = 30
	name := "Go学习者" // 短变量声明
	salary := 5000.50
	isEmployed := true

	// 输出到控制台
	fmt.Println("Hello, " + name + "!")
	fmt.Printf("年龄: %d, 薪资: %.2f, 就业状态: %t\n", age, salary, isEmployed)

	// 条件语句
	if age >= 18 {
		fmt.Println("成年人")
	} else {
		fmt.Println("未成年人")
	}

	// switch语句
	switch age {
	case 0:
		fmt.Println("婴儿")
	case 1, 2:
		fmt.Println("幼儿")
	default:
		fmt.Println("其他年龄段")
	}

	// for循环
	fmt.Println("\n循环示例:")
	for i := 1; i <= 5; i++ {
		fmt.Printf("第 %d 次循环\n", i)
	}

	// while循环的Go实现
	j := 1
	fmt.Println("\nWhile循环示例:")
	for j <= 3 {
		fmt.Printf("j = %d\n", j)
		j++
	}

	// 数组操作
	languages := [3]string{"Go", "Python", "Java"}
	fmt.Println("\n数组内容:")
	for i, lang := range languages {
		fmt.Printf("索引 %d: %s\n", i, lang)
	}

	// 切片操作
	fruits := []string{"苹果", "香蕉", "橙子"}
	fruits = append(fruits, "葡萄") // 添加元素
	fmt.Println("\n切片内容:", fruits)
	fmt.Println("切片长度:", len(fruits))
	fmt.Println("切片容量:", cap(fruits))

	// 方法调用
	sum := addNumbers(10, 20)
	fmt.Printf("\n10 + 20 = %d\n", sum)

	// 对象创建和使用
	person := Person{Name: "张三", Age: 28}
	fmt.Printf("\n创建的人物对象: %s, %d岁\n", person.Name, person.Age)
	fmt.Printf("问候: %s\n", person.Greet())

	// 指针操作
	personPtr := &person
	personPtr.Age = 29 // 通过指针修改值
	fmt.Printf("\n修改后的年龄: %d\n", person.Age)
}

// 函数定义
func addNumbers(a, b int) int {
	return a + b
}

// 结构体定义
type Person struct {
	Name string
	Age  int
}

// 结构体方法
func (p Person) Greet() string {
	return fmt.Sprintf("你好，我是%s，今年%d岁", p.Name, p.Age)
}
```

### 集合与映射快速示例

```go
package main

import (
	"fmt"
	"sort"
	"strings"
)

func main() {
	// 切片 (动态数组)
	fmt.Println("=== 切片操作 ===")
	colors := []string{"红色", "蓝色", "绿色"}
	colors = append(colors, "黄色", "紫色")
	fmt.Println("颜色列表:", colors)

	// 切片的切片
	subColors := colors[1:3] // 包含索引1, 不包含索引3
	fmt.Println("子切片:", subColors)

	// 切片遍历
	fmt.Println("\n遍历颜色:")
	for i, color := range colors {
		fmt.Printf("%d: %s\n", i, color)
	}

	// 映射 (Map)
	fmt.Println("\n=== 映射操作 ===")
	scores := map[string]int{
		"张三": 85,
		"李四": 92,
		"王五": 78,
	}

	// 添加键值对
	scores["赵六"] = 88

	// 获取值
	fmt.Printf("李四的分数: %d\n", scores["李四"])

	// 检查键是否存在
	if score, exists := scores["钱七"]; exists {
		fmt.Printf("钱七的分数: %d\n", score)
	} else {
		fmt.Println("钱七不存在")
	}

	// 删除键值对
	delete(scores, "王五")

	// 遍历映射
	fmt.Println("\n所有成绩:")
	for name, score := range scores {
		fmt.Printf("%s: %d\n", name, score)
	}

	// 映射的键排序
	fmt.Println("\n按姓名排序后的成绩:")
	names := make([]string, 0, len(scores))
	for name := range scores {
		names = append(names, name)
	}
	sort.Strings(names)

	for _, name := range names {
		fmt.Printf("%s: %d\n", name, scores[name])
	}

	// 切片排序
	fmt.Println("\n=== 切片排序 ===")	numbers := []int{3, 1, 4, 1, 5, 9, 2, 6}
	sort.Ints(numbers)
	fmt.Println("排序后的数字:", numbers)

	// 字符串切片排序
	stringsSlice := []string{"orange", "apple", "banana", "pear"}
	sort.Strings(stringsSlice)
	fmt.Println("排序后的字符串:", stringsSlice)

	// 自定义排序
	fmt.Println("\n=== 自定义排序 ===")
	people := []struct {
		Name string
		Age  int
	}{
		{"Alice", 25},
		{"Bob", 30},
		{"Charlie", 22},
		{"David", 28},
	}

	// 按年龄排序
	sort.Slice(people, func(i, j int) bool {
		return people[i].Age < people[j].Age
	})

	fmt.Println("按年龄排序的人员:")
	for _, p := range people {
		fmt.Printf("%s: %d\n", p.Name, p.Age)
	}
}
```

### 文件操作快速示例

```go
package main

import (
	"bufio"
	"fmt"
	"io"
	"os"
	"strings"
)

func main() {
	fileName := "example.txt"

	// 写入文件
	fmt.Println("=== 写入文件 ===")
	content := "这是第一行\n这是第二行\n这是第三行"
	err := os.WriteFile(fileName, []byte(content), 0644)
	if err != nil {
		fmt.Printf("写入文件失败: %v\n", err)
		return
	}
	fmt.Println("文件写入成功")

	// 读取文件 (全部读取)
	fmt.Println("\n=== 读取文件(全部) ===")
	readContent, err := os.ReadFile(fileName)
	if err != nil {
		fmt.Printf("读取文件失败: %v\n", err)
		return
	}
	fmt.Printf("文件内容:\n%s\n", readContent)

	// 按行读取 (使用bufio)
	fmt.Println("\n=== 按行读取 ===")
	file, err := os.Open(fileName)
	if err != nil {
		fmt.Printf("打开文件失败: %v\n", err)
		return
	}
	defer file.Close() // 确保文件关闭

	scanner := bufio.NewScanner(file)
	lineNum := 1
	for scanner.Scan() {
		fmt.Printf("第%d行: %s\n", lineNum, scanner.Text())
		lineNum++
	}

	if err := scanner.Err(); err != nil {
		fmt.Printf("扫描文件错误: %v\n", err)
	}

	// 追加内容
	fmt.Println("\n=== 追加内容 ===")
	additionalContent := "\n这是追加的内容"
	f, err := os.OpenFile(fileName, os.O_APPEND|os.O_WRONLY, 0644)
	if err != nil {
		fmt.Printf("打开文件失败: %v\n", err)
		return
	}
	defer f.Close()

	n, err := f.WriteString(additionalContent)
	if err != nil {
		fmt.Printf("追加内容失败: %v\n", err)
		return
	}
	fmt.Printf("成功追加 %d 个字节\n", n)

	// 使用bufio写入
	fmt.Println("\n=== 使用bufio写入 ===")
	outputFile, err := os.Create("output.txt")
	if err != nil {
		fmt.Printf("创建文件失败: %v\n", err)
		return
	}
	defer outputFile.Close()

	writer := bufio.NewWriter(outputFile)
	writer.WriteString("这是使用bufio写入的内容\n")
	writer.WriteString("第二行内容\n")
	// 刷新缓冲区确保写入磁盘
	if err := writer.Flush(); err != nil {
		fmt.Printf("刷新缓冲区失败: %v\n", err)
		return
	}
	fmt.Println("bufio写入成功")

	// 复制文件
	fmt.Println("\n=== 复制文件 ===")
	srcFile, err := os.Open(fileName)
	if err != nil {
		fmt.Printf("打开源文件失败: %v\n", err)
		return
	}
	defer srcFile.Close()

	dstFile, err := os.Create("copy_example.txt")
	if err != nil {
		fmt.Printf("创建目标文件失败: %v\n", err)
		return
	}
	defer dstFile.Close()

	n, err = io.Copy(dstFile, srcFile)
	if err != nil {
		fmt.Printf("复制文件失败: %v\n", err)
		return
	}
	fmt.Printf("文件复制成功，复制了 %d 个字节\n", n)

	// 删除文件
	fmt.Println("\n=== 删除文件 ===")
	if err := os.Remove("copy_example.txt"); err != nil {
		fmt.Printf("删除文件失败: %v\n", err)
	}

	if err := os.Remove("output.txt"); err != nil {
		fmt.Printf("删除文件失败: %v\n", err)
	}

	fmt.Println("临时文件删除操作完成")

	// 检查文件是否存在
	fmt.Println("\n=== 检查文件是否存在 ===")
	if _, err := os.Stat(fileName); os.IsNotExist(err) {
		fmt.Printf("文件 %s 不存在\n", fileName)
	} else {
		fmt.Printf("文件 %s 存在\n", fileName)
	}
}
```

### 并发编程快速示例

```go
package main

import (
	"fmt"
	"sync"
	"time"
)

func main() {
	// 基本Goroutine示例
	fmt.Println("=== 基本Goroutine示例 ===")
	fmt.Println("主程序开始")
	go sayHello() // 启动一个新的goroutine
	fmt.Println("主程序继续执行")
	time.Sleep(1 * time.Second) // 等待goroutine执行完成
	fmt.Println("主程序结束")

	// 使用WaitGroup等待多个goroutine
	fmt.Println("\n=== 使用WaitGroup ===")
	var wg sync.WaitGroup
	
	// 启动5个goroutine
	for i := 1; i <= 5; i++ {
		wg.Add(1) // 增加计数器
		go func(id int) {
			defer wg.Done() // 完成时减少计数器
			fmt.Printf("Goroutine %d 开始\n", id)
			time.Sleep(500 * time.Millisecond)
			fmt.Printf("Goroutine %d 结束\n", id)
		}(i) // 传递参数，避免闭包问题
	}

	fmt.Println("等待所有goroutine完成...")
	wg.Wait() // 等待所有goroutine完成
	fmt.Println("所有goroutine已完成")

	// Channel基本操作
	fmt.Println("\n=== Channel基本操作 ===")
	ch := make(chan string) // 创建一个无缓冲channel
	
	go func() {
		ch <- "Hello from channel" // 发送数据到channel
		fmt.Println("发送完成")
	}()

	msg := <-ch // 从channel接收数据
	fmt.Println("收到:", msg)

	// 关闭channel并遍历
	fmt.Println("\n=== 关闭channel并遍历 ===")
	numCh := make(chan int, 5) // 创建带缓冲的channel
	
	// 发送数据
	for i := 1; i <= 5; i++ {
		numCh <- i
	}
	close(numCh) // 关闭channel

	// 遍历channel
	fmt.Println("从channel接收所有数据:")
	for num := range numCh {
		fmt.Printf("%d ", num)
	}
	fmt.Println()

	// Select语句
	fmt.Println("\n=== Select语句 ===")
	ch1 := make(chan string)
	ch2 := make(chan string)

	go func() {
		time.Sleep(2 * time.Second)
		ch1 <- "来自ch1的数据"
	}()

	go func() {
		time.Sleep(1 * time.Second)
		ch2 <- "来自ch2的数据"
	}()

	// 使用select等待多个channel
	for i := 0; i < 2; i++ {
		select {
		case msg1 := <-ch1:
			fmt.Println("收到ch1:", msg1)
		case msg2 := <-ch2:
			fmt.Println("收到ch2:", msg2)
		case <-time.After(3 * time.Second):
			fmt.Println("超时")
		}
	}

	// 使用互斥锁
	fmt.Println("\n=== 使用互斥锁 ===")
	var mutex sync.Mutex
	counter := 0
	
	for i := 0; i < 1000; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			mutex.Lock() // 获取锁
			defer mutex.Unlock() // 确保释放锁
			counter++
		}()
	}

	wg.Wait()
	fmt.Printf("计数器最终值: %d\n", counter)

	// 使用读写锁
	fmt.Println("\n=== 使用读写锁 ===")
	var rwMutex sync.RWMutex
	sharedData := 0
	
	// 启动多个读goroutine
	for i := 0; i < 5; i++ {
		wg.Add(1)
		go func(id int) {
			defer wg.Done()
			rwMutex.RLock() // 获取读锁
			defer rwMutex.RUnlock() // 释放读锁
			fmt.Printf("读goroutine %d 读取数据: %d\n", id, sharedData)
			time.Sleep(100 * time.Millisecond)
		}(i)
	}

	// 启动写goroutine
	wg.Add(1)
	go func() {
		defer wg.Done()
		time.Sleep(50 * time.Millisecond) // 稍微延迟，让读goroutine先执行
		rwMutex.Lock() // 获取写锁
		defer rwMutex.Unlock() // 释放写锁
		sharedData = 42
		fmt.Println("写goroutine 更新数据为:", sharedData)
	}()

	wg.Wait()
	fmt.Println("读写锁示例完成")
}

func sayHello() {
	time.Sleep(500 * time.Millisecond)
	fmt.Println("Hello from goroutine!")
}
```

## 关键API速查表

### 1. 基本数据类型

| 类型 | 大小 | 范围 | 示例 |
|------|------|------|------|
| `int` | 32或64位 | 取决于系统 | `var i int = 42` |
| `int8` | 8位 | -128到127 | `var i int8 = 100` |
| `int16` | 16位 | -32768到32767 | `var i int16 = 30000` |
| `int32` | 32位 | -2^31到2^31-1 | `var i int32 = 1000000` |
| `int64` | 64位 | -2^63到2^63-1 | `var i int64 = 10000000000` |
| `uint` | 32或64位 | 0到取决于系统 | `var u uint = 42` |
| `uint8` (byte) | 8位 | 0到255 | `var b byte = 255` |
| `uint16` | 16位 | 0到65535 | `var u uint16 = 65535` |
| `uint32` | 32位 | 0到2^32-1 | `var u uint32 = 4294967295` |
| `uint64` | 64位 | 0到2^64-1 | `var u uint64 = 18446744073709551615` |
| `float32` | 32位 | IEEE-754 | `var f float32 = 3.14` |
| `float64` | 64位 | IEEE-754 | `var f float64 = 3.1415926535` |
| `complex64` | 64位 | 复数 | `var c complex64 = 1 + 2i` |
| `complex128` | 128位 | 复数 | `var c complex128 = 1 + 2i` |
| `bool` | 1位 | true/false | `var b bool = true` |
| `string` | 引用类型 | 字符串 | `var s string = "hello"` |
| `rune` | 32位 | Unicode码点 | `var r rune = '中'` |

### 2. 字符串处理 (strings包)

| 函数签名 | 描述 | 示例 |
|---------|------|------|
| `len(s string) int` | 获取字符串长度 | `len("hello")` → 5 |
| `strings.Contains(s, substr string) bool` | 是否包含子串 | `strings.Contains("hello", "ell")` → true |
| `strings.Count(s, substr string) int` | 子串出现次数 | `strings.Count("hello", "l")` → 2 |
| `strings.HasPrefix(s, prefix string) bool` | 是否以指定前缀开始 | `strings.HasPrefix("hello", "he")` → true |
| `strings.HasSuffix(s, suffix string) bool` | 是否以指定后缀结束 | `strings.HasSuffix("hello", "lo")` → true |
| `strings.Index(s, substr string) int` | 子串首次出现位置 | `strings.Index("hello", "l")` → 2 |
| `strings.LastIndex(s, substr string) int` | 子串最后出现位置 | `strings.LastIndex("hello", "l")` → 3 |
| `strings.Join(elems []string, sep string) string` | 连接字符串切片 | `strings.Join([]string{"a","b"}, ",")` → "a,b" |
| `strings.Replace(s, old, new string, n int) string` | 替换子串 | `strings.Replace("hello", "ll", "xx", 1)` → "hexxo" |
| `strings.ReplaceAll(s, old, new string) string` | 替换所有子串 | `strings.ReplaceAll("hello", "l", "x")` → "hexxo" |
| `strings.Split(s, sep string) []string` | 分割字符串 | `strings.Split("a,b,c", ",")` → ["a","b","c"] |
| `strings.ToLower(s string) string` | 转小写 | `strings.ToLower("Hello")` → "hello" |
| `strings.ToUpper(s string) string` | 转大写 | `strings.ToUpper("Hello")` → "HELLO" |
| `strings.TrimSpace(s string) string` | 去除首尾空白 | `strings.TrimSpace("  hello  ")` → "hello" |
| `strings.Trim(s, cutset string) string` | 去除首尾指定字符 | `strings.Trim("!!hello!!", "!")` → "hello" |
| `strings.TrimLeft(s, cutset string) string` | 去除左侧指定字符 | `strings.TrimLeft("!!hello", "!")` → "hello" |
| `strings.TrimRight(s, cutset string) string` | 去除右侧指定字符 | `strings.TrimRight("hello!!", "!")` → "hello" |
| `strings.Fields(s string) []string` | 按空白分割字符串 | `strings.Fields("hello world")` → ["hello","world"] |
| `strings.Repeat(s string, count int) string` | 重复字符串 | `strings.Repeat("ha", 3)` → "hahaha" |

### 3. 切片操作

| 操作 | 描述 | 示例 |
|------|------|------|
| `make([]T, len, cap) []T` | 创建切片 | `make([]int, 5, 10)` |
| `s := []T{}` | 创建空切片 | `s := []int{}` |
| `s := []T{v1, v2, ...}` | 创建并初始化 | `s := []int{1, 2, 3}` |
| `s = append(s, v)` | 添加元素 | `s = append(s, 4)` |
| `s = append(s, v1, v2, ...)` | 添加多个元素 | `s = append(s, 4, 5)` |
| `s = append(s, s2...)` | 添加另一个切片的所有元素 | `s = append(s, s2...)` |
| `len(s)` | 获取切片长度 | `len(s)` |
| `cap(s)` | 获取切片容量 | `cap(s)` |
| `s[low:high]` | 获取子切片 | `s[1:3]` |
| `copy(dst, src []T) int` | 复制切片 | `copy(dst, src)` |

### 4. 映射操作

| 操作 | 描述 | 示例 |
|------|------|------|
| `m := make(map[K]V)` | 创建映射 | `m := make(map[string]int)` |
| `m := map[K]V{k1: v1, k2: v2}` | 创建并初始化 | `m := map[string]int{"a": 1, "b": 2}` |
| `m[k] = v` | 设置键值对 | `m["c"] = 3` |
| `v, exists := m[k]` | 获取值并检查键是否存在 | `v, exists := m["a"]` |
| `delete(m, k)` | 删除键值对 | `delete(m, "a")` |
| `len(m)` | 获取映射长度 | `len(m)` |

### 5. fmt包常用函数

| 函数签名 | 描述 | 示例 |
|---------|------|------|
| `fmt.Println(a ...interface{}) (n int, err error)` | 打印并换行 | `fmt.Println("hello")` |
| `fmt.Print(a ...interface{}) (n int, err error)` | 打印不换行 | `fmt.Print("hello")` |
| `fmt.Printf(format string, a ...interface{}) (n int, err error)` | 格式化打印 | `fmt.Printf("%d, %s", 42, "hello")` |
| `fmt.Sprintf(format string, a ...interface{}) string` | 格式化字符串 | `s := fmt.Sprintf("%d, %s", 42, "hello")` |
| `fmt.Scan(a ...interface{}) (n int, err error)` | 从标准输入扫描 | `fmt.Scan(&x)` |
| `fmt.Scanf(format string, a ...interface{}) (n int, err error)` | 格式化扫描 | `fmt.Scanf("%d", &x)` |
| `fmt.Scanln(a ...interface{}) (n int, err error)` | 扫描一行 | `fmt.Scanln(&x)` |

### 6. 错误处理

| 相关函数/类型 | 描述 | 示例 |
|--------------|------|------|
| `error` 接口 | 错误接口定义 | `type error interface { Error() string }` |
| `errors.New(text string) error` | 创建错误 | `return errors.New("错误信息")` |
| `fmt.Errorf(format string, a ...interface{}) error` | 格式化错误 | `return fmt.Errorf("错误: %v", err)` |
| `defer` 语句 | 延迟执行 | `defer file.Close()` |
| `panic()` 函数 | 引发恐慌 | `panic("程序崩溃")` |
| `recover()` 函数 | 恢复恐慌 | `recover()` |

### 7. 并发编程 (sync包)

| 类型/函数 | 描述 | 主要方法/用途 |
|----------|------|-------------|
| `sync.WaitGroup` | 等待一组goroutine完成 | `Add()`, `Done()`, `Wait()` |
| `sync.Mutex` | 互斥锁 | `Lock()`, `Unlock()` |
| `sync.RWMutex` | 读写锁 | `RLock()`, `RUnlock()`, `Lock()`, `Unlock()` |
| `sync.Once` | 确保函数只执行一次 | `Do()` |
| `sync.Map` | 并发安全的映射 | `Load()`, `Store()`, `Delete()`, `Range()` |
| `sync.Cond` | 条件变量 | `Wait()`, `Signal()`, `Broadcast()` |
| `sync.Pool` | 对象池 | `Get()`, `Put()` |

### 8. time包常用函数

| 函数签名 | 描述 | 示例 |
|---------|------|------|
| `time.Now() Time` | 获取当前时间 | `now := time.Now()` |
| `time.Sleep(d Duration)` | 睡眠指定时间 | `time.Sleep(1 * time.Second)` |
| `time.Since(t Time) Duration` | 计算时间差 | `elapsed := time.Since(startTime)` |
| `time.Until(t Time) Duration` | 计算到指定时间的时间差 | `remaining := time.Until(futureTime)` |
| `time.Parse(layout, value string) (Time, error)` | 解析时间字符串 | `t, err := time.Parse("2006-01-02", "2023-05-15")` |
| `t.Format(layout string) string` | 格式化时间 | `s := t.Format("2006-01-02 15:04:05")` |

### 9. os包常用函数

| 函数签名 | 描述 | 示例 |
|---------|------|------|
| `os.Getwd() (dir string, err error)` | 获取当前工作目录 | `dir, err := os.Getwd()` |
| `os.Chdir(dir string) error` | 切换工作目录 | `err := os.Chdir("/path/to/dir")` |
| `os.Mkdir(name string, perm FileMode) error` | 创建目录 | `err := os.Mkdir("mydir", 0755)` |
| `os.MkdirAll(path string, perm FileMode) error` | 递归创建目录 | `err := os.MkdirAll("/path/to/dir", 0755)` |
| `os.Remove(name string) error` | 删除文件或空目录 | `err := os.Remove("file.txt")` |
| `os.RemoveAll(path string) error` | 递归删除 | `err := os.RemoveAll("/path/to/dir")` |
| `os.Rename(oldpath, newpath string) error` | 重命名文件/目录 | `err := os.Rename("old.txt", "new.txt")` |
| `os.ReadFile(name string) ([]byte, error)` | 读取文件内容 | `data, err := os.ReadFile("file.txt")` |
| `os.WriteFile(name string, data []byte, perm FileMode) error` | 写入文件内容 | `err := os.WriteFile("file.txt", data, 0644)` |
| `os.Open(name string) (*os.File, error)` | 打开文件 | `file, err := os.Open("file.txt")` |
| `os.Create(name string) (*os.File, error)` | 创建文件 | `file, err := os.Create("file.txt")` |
| `os.OpenFile(name string, flag int, perm FileMode) (*os.File, error)` | 打开或创建文件 | `file, err := os.OpenFile("file.txt", os.O_WRONLY|os.O_APPEND, 0644)` |

### 10. io包常用接口和函数

| 接口/函数 | 描述 | 主要方法/用途 |
|----------|------|-------------|
| `io.Reader` 接口 | 读取数据的接口 | `Read(p []byte) (n int, err error)` |
| `io.Writer` 接口 | 写入数据的接口 | `Write(p []byte) (n int, err error)` |
| `io.Copy(dst Writer, src Reader) (written int64, err error)` | 复制数据 | 从src复制到dst |
| `io.CopyN(dst Writer, src Reader, n int64) (written int64, err error)` | 复制指定字节数 | 从src复制n字节到dst |
| `io.ReadAll(r Reader) ([]byte, error)` | 读取所有数据 | 读取r中的所有数据 |
| `io.ReadFile(name string) ([]byte, error)` | 读取文件内容 | 读取整个文件内容 |
| `io.WriteFile(name string, data []byte, perm FileMode) error` | 写入文件内容 | 将数据写入文件 |

## 常见代码模板

### 1. 主函数模板

```go
package main

import (
	"fmt"
	// 其他导入
)

func main() {
	// 程序逻辑
	fmt.Println("Hello, World!")
}
```

### 2. 错误处理模板

```go
// 基本错误处理
func process() error {
	// 执行操作
	if err := doSomething(); err != nil {
		return fmt.Errorf("执行操作失败: %w", err) // 使用%w包装错误
	}
	return nil
}

// 调用错误处理
func main() {
	if err := process(); err != nil {
		fmt.Printf("错误: %v\n", err)
		os.Exit(1)
	}
}

// 带recover的错误恢复
defer func() {
	if r := recover(); r != nil {
		fmt.Printf("程序恢复，捕获到panic: %v\n", r)
	}
}()
```

### 3. 命令行参数解析

```go
package main

import (
	"flag"
	"fmt"
)

func main() {
	// 定义命令行参数
	name := flag.String("name", "world", "用户名")
	age := flag.Int("age", 0, "年龄")
	verbose := flag.Bool("verbose", false, "是否显示详细信息")
	
	// 解析命令行参数
	flag.Parse()
	
	// 使用参数
	fmt.Printf("Hello, %s!\n", *name)
	if *verbose {
		fmt.Printf("年龄: %d\n", *age)
	}
	
	// 解析非选项参数
	args := flag.Args()
	if len(args) > 0 {
		fmt.Printf("其他参数: %v\n", args)
	}
}
```

### 4. HTTP服务器

```go
package main

import (
	"fmt"
	"net/http"
)

func main() {
	// 定义路由
	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintf(w, "Hello, HTTP!\n")
	})
	
	http.HandleFunc("/api/data", func(w http.ResponseWriter, r *http.Request) {
		// 设置响应头
		w.Header().Set("Content-Type", "application/json")
		// 返回JSON数据
		fmt.Fprintf(w, `{"status": "success", "message": "Hello from API"}`)
	})
	
	// 启动服务器
	fmt.Println("服务器启动在 http://localhost:8080")
	if err := http.ListenAndServe(":8080", nil); err != nil {
		fmt.Printf("服务器启动失败: %v\n", err)
	}
}
```

### 5. 定时器和定期任务

```go
package main

import (
	"fmt"
	"time"
)

func main() {
	// 单次定时器
	timer := time.AfterFunc(3*time.Second, func() {
		fmt.Println("3秒后执行一次")
	})
	defer timer.Stop() // 确保定时器停止

	// 周期性任务
	ticker := time.NewTicker(1 * time.Second)
	defer ticker.Stop()

	// 计数器
	count := 0
	maxCount := 5

	// 处理定期任务
	for range ticker.C {
		count++
		fmt.Printf("第%d次执行\n", count)
		if count >= maxCount {
			break
		}
	}

	fmt.Println("定期任务完成")

	// 等待单次定时器执行
	time.Sleep(4 * time.Second)
}
```

## 开发建议

1. **代码风格**：
   - 使用短变量声明 `:=` 进行局部变量初始化
   - 遵循Go格式化标准 (使用 `gofmt` 工具)
   - 使用 `go vet` 检查潜在问题
   - 保持适当的函数长度和复杂性

2. **错误处理**：
   - 不要忽略错误
   - 使用 `fmt.Errorf` 和 `%w` 包装错误
   - 尽早返回错误，避免嵌套
   - 为错误提供有用的上下文信息

3. **并发编程**：
   - 使用 `WaitGroup` 等待goroutine完成
   - 避免共享可变状态
   - 使用互斥锁保护共享资源
   - 合理使用channel进行通信
   - 避免goroutine泄漏

4. **性能优化**：
   - 预分配切片容量 (使用 `make([]T, 0, cap)`) 
   - 避免频繁的内存分配
   - 使用 `sync.Pool` 复用对象
   - 减少锁的粒度

5. **最佳实践**：
   - 遵循Go的惯例和设计模式
   - 使用接口进行抽象
   - 编写单元测试
   - 使用依赖注入提高可测试性
   - 保持代码简洁