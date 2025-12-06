// Go语言goroutine并发编程示例
// 演示：goroutine创建、通道通信、同步机制

package main

import (
	"fmt"
	"time"
)

// 工作函数 - 将在goroutine中执行
func worker(id int, jobs <-chan int, results chan<- int) {
	for j := range jobs {
		fmt.Printf("Worker %d 开始处理任务 %d\n", id, j)
		// 模拟工作耗时
		time.Sleep(time.Second)
		fmt.Printf("Worker %d 完成任务 %d\n", id, j)
		// 发送结果到结果通道
		results <- j * 2
	}
}

// 无缓冲通道示例 - 同步通信
func syncExample() {
	// 创建无缓冲通道
	ch := make(chan string)

	// 启动goroutine
	go func() {
		fmt.Println("goroutine开始执行")
		// 发送数据到通道（会阻塞直到有接收者）
		ch <- "goroutine完成"
		fmt.Println("goroutine发送完成")
	}()

	fmt.Println("主goroutine等待数据")
	// 从通道接收数据（会阻塞直到有发送者）
	message := <-ch
	fmt.Println("收到消息:", message)
}

// 带缓冲通道示例
func bufferedChannelExample() {
	// 创建带缓冲的通道
	ch := make(chan int, 3)

	// 向通道发送数据（不会阻塞，因为缓冲区有空间）
	ch <- 1
	ch <- 2
	ch <- 3
	fmt.Println("已发送三个元素到缓冲区")

	// 接收数据
	fmt.Println("接收到:", <-ch)
	fmt.Println("接收到:", <-ch)
	fmt.Println("接收到:", <-ch)
}

func main() {
	fmt.Println("=== 工作池模式示例 ===")
	// 工作池模式
	// 创建任务和结果通道
	jobs := make(chan int, 100)
	results := make(chan int, 100)

	// 启动多个worker goroutine
	const numWorkers = 3
	for w := 1; w <= numWorkers; w++ {
		go worker(w, jobs, results)
	}

	// 发送任务
	for j := 1; j <= 9; j++ {
		jobs <- j
	}
	close(jobs) // 关闭任务通道，表示没有更多任务

	// 收集结果
	for a := 1; a <= 9; a++ {
		<-results // 接收结果
	}

	fmt.Println("\n=== 无缓冲通道同步示例 ===")
	syncExample()

	fmt.Println("\n=== 带缓冲通道示例 ===")
	bufferedChannelExample()
}