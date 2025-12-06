# Go语言结构体(Structs)知识点

## 核心概念速查

### 1. 结构体基础
- **概念**：结构体是一种复合数据类型，用于将不同类型的数据字段组合在一起
- **声明方式**：使用`type`和`struct`关键字
- **特点**：
  - 可以包含不同类型的字段
  - 支持嵌套和匿名字段
  - 可以定义方法
  - 是值类型
- **快速示例**：
  ```go
  // 基本结构体声明
  type Person struct {
      Name    string
      Age     int
      Address string
  }
  
  // 创建结构体实例
  func main() {
      // 方式1：指定字段名
      p1 := Person{
          Name:    "张三",
          Age:     30,
          Address: "北京",
      }
      
      // 方式2：按顺序赋值
      p2 := Person{"李四", 25, "上海"}
      
      // 方式3：先声明再赋值
      var p3 Person
      p3.Name = "王五"
      p3.Age = 35
      p3.Address = "广州"
      
      // 方式4：使用new关键字（返回指针）
      p4 := new(Person)
      p4.Name = "赵六"
  }
  ```

### 2. 结构体字段
- **字段可见性**：
  - 首字母大写：导出字段，可在包外访问
  - 首字母小写：非导出字段，仅在包内访问
- **字段标签(Tag)**：
  - 用于给字段添加元数据
  - 常用于序列化/反序列化、验证等
- **零值**：未初始化的结构体字段使用各自类型的零值
- **快速示例**：
  ```go
  // 包含不同可见性字段的结构体
  type User struct {
      ID        int       // 导出字段
      Name      string    // 导出字段
      password  string    // 非导出字段
      CreatedAt time.Time // 导出字段
  }
  
  // 带标签的结构体
  type Product struct {
      ID    int    `json:"id" validate:"required"`
      Name  string `json:"name" validate:"required,min=2,max=100"`
      Price float64 `json:"price" validate:"required,gt=0"`
  }
  
  // 结构体零值示例
  func zeroValueExample() {
      var u User
      fmt.Println(u.ID)        // 输出: 0
      fmt.Println(u.Name)      // 输出: ""
      fmt.Println(u.CreatedAt) // 输出: 0001-01-01 00:00:00 +0000 UTC
  }
  ```

### 3. 结构体方法
- **概念**：与结构体关联的函数，允许使用结构体实例调用
- **接收器(Receiver)**：
  - 值接收器：`func (s StructType) methodName()`
  - 指针接收器：`func (s *StructType) methodName()`
- **区别**：
  - 值接收器：方法内修改不会影响原结构体
  - 指针接收器：方法内修改会影响原结构体
  - 指针接收器更高效（避免复制大结构体）
- **快速示例**：
  ```go
  type Rectangle struct {
      Width, Height float64
  }
  
  // 值接收器方法
  func (r Rectangle) Area() float64 {
      return r.Width * r.Height
  }
  
  // 指针接收器方法
  func (r *Rectangle) Scale(factor float64) {
      r.Width *= factor
      r.Height *= factor
  }
  
  func methodExample() {
      rect := Rectangle{10, 5}
      fmt.Println("面积:", rect.Area()) // 输出: 面积: 50
      
      rect.Scale(2)
      fmt.Println("缩放后宽度:", rect.Width) // 输出: 缩放后宽度: 20
      fmt.Println("缩放后面积:", rect.Area()) // 输出: 缩放后面积: 200
  }
  ```

### 4. 嵌套结构体
- **概念**：在结构体中嵌入其他结构体作为字段
- **匿名字段**：只指定类型，不指定字段名
- **字段提升(Promotion)**：嵌入的匿名字段的导出字段可以直接通过外部结构体访问
- **快速示例**：
  ```go
  type Address struct {
      City    string
      Street  string
      ZipCode string
  }
  
  type Contact struct {
      Email    string
      Phone    string
  }
  
  // 嵌套结构体
  type Employee struct {
      Name    string
      Age     int
      Address Address  // 具名字段
      Contact         // 匿名字段
  }
  
  func nestedExample() {
      emp := Employee{
          Name: "张三",
          Age:  30,
          Address: Address{
              City:    "北京",
              Street:  "朝阳区",
              ZipCode: "100000",
          },
          Contact: Contact{
              Email: "zhangsan@example.com",
              Phone: "13800138000",
          },
      }
      
      fmt.Println("姓名:", emp.Name)              // 输出: 姓名: 张三
      fmt.Println("城市:", emp.Address.City)     // 输出: 城市: 北京
      fmt.Println("邮箱:", emp.Email)            // 输出: 邮箱: zhangsan@example.com (字段提升)
      fmt.Println("电话:", emp.Contact.Phone)   // 输出: 电话: 13800138000
  }
  ```

### 5. 结构体与接口
- **实现方式**：如果结构体实现了接口定义的所有方法，则该结构体类型自动实现了该接口
- **多态**：可以将实现了接口的结构体实例赋值给接口类型变量
- **值接收者vs指针接收者**：
  - 值接收者：值和指针都可以实现接口
  - 指针接收者：只有指针可以实现接口
- **快速示例**：
  ```go
  // 定义接口
  type Shape interface {
      Area() float64
      Perimeter() float64
  }
  
  // Rectangle实现Shape接口
  type Rectangle struct {
      Width, Height float64
  }
  
  func (r Rectangle) Area() float64 {
      return r.Width * r.Height
  }
  
  func (r Rectangle) Perimeter() float64 {
      return 2 * (r.Width + r.Height)
  }
  
  // Circle实现Shape接口
  type Circle struct {
      Radius float64
  }
  
  func (c Circle) Area() float64 {
      return math.Pi * c.Radius * c.Radius
  }
  
  func (c Circle) Perimeter() float64 {
      return 2 * math.Pi * c.Radius
  }
  
  // 使用接口
  func printShapeInfo(s Shape) {
      fmt.Printf("面积: %.2f, 周长: %.2f\n", s.Area(), s.Perimeter())
  }
  
  func interfaceExample() {
      rect := Rectangle{10, 5}
      circle := Circle{3}
      
      printShapeInfo(rect)  // 输出: 面积: 50.00, 周长: 30.00
      printShapeInfo(circle) // 输出: 面积: 28.27, 周长: 18.85
  }
  ```

### 6. 结构体比较
- **可比较性**：
  - 如果结构体的所有字段都是可比较的，则该结构体是可比较的
  - 可以使用`==`和`!=`运算符进行比较
  - 切片、映射和函数类型的字段不可比较
- **深度比较**：对于包含不可比较字段的结构体，可以使用`reflect.DeepEqual()`进行深度比较
- **快速示例**：
  ```go
  type Point struct {
      X, Y int
  }
  
  type ComplexData struct {
      Name  string
      Data  []int // 切片字段，使结构体不可比较
  }
  
  func compareExample() {
      // 可比较结构体
      p1 := Point{1, 2}
      p2 := Point{1, 2}
      p3 := Point{3, 4}
      
      fmt.Println(p1 == p2) // 输出: true
      fmt.Println(p1 == p3) // 输出: false
      
      // 不可比较结构体
      d1 := ComplexData{Name: "测试", Data: []int{1, 2, 3}}
      d2 := ComplexData{Name: "测试", Data: []int{1, 2, 3}}
      
      // fmt.Println(d1 == d2) // 编译错误：invalid operation: d1 == d2 (struct containing []int cannot be compared)
      
      // 使用reflect.DeepEqual进行深度比较
      fmt.Println(reflect.DeepEqual(d1, d2)) // 输出: true
  }
  ```

### 7. 结构体的内存布局
- **对齐规则**：Go会根据字段类型自动进行内存对齐，提高访问效率
- **字段顺序**：合理安排字段顺序可以减少内存占用
- **内存布局**：结构体的内存布局是连续的，字段按照声明顺序排列
- **快速示例**：
  ```go
  // 内存占用示例
  type BadLayout struct {
      a bool // 1字节
      b int64 // 8字节
      c bool // 1字节
  }
  
  type GoodLayout struct {
      a bool // 1字节
      c bool // 1字节
      b int64 // 8字节
  }
  
  func memoryLayoutExample() {
      fmt.Println("BadLayout 大小:", unsafe.Sizeof(BadLayout{}))  // 通常是24字节
      fmt.Println("GoodLayout 大小:", unsafe.Sizeof(GoodLayout{})) // 通常是16字节
  }
  ```

### 8. 结构体的序列化和反序列化
- **JSON序列化**：使用`encoding/json`包
  - `json.Marshal()`: 结构体转JSON
  - `json.Unmarshal()`: JSON转结构体
- **XML序列化**：使用`encoding/xml`包
- **其他格式**：支持YAML、Protobuf等
- **快速示例**：
  ```go
  type User struct {
      ID        int       `json:"id"`
      Name      string    `json:"name"`
      Email     string    `json:"email,omitempty"` // omitempty: 空值不序列化
      CreatedAt time.Time `json:"created_at"`
  }
  
  func jsonExample() {
      user := User{
          ID:        1,
          Name:      "张三",
          Email:     "",
          CreatedAt: time.Now(),
      }
      
      // 序列化
      data, err := json.Marshal(user)
      if err != nil {
          log.Fatal(err)
      }
      fmt.Println("JSON:", string(data))
      
      // 反序列化
      var decodedUser User
      jsonStr := `{"id":2,"name":"李四","created_at":"2023-01-01T00:00:00Z"}`
      err = json.Unmarshal([]byte(jsonStr), &decodedUser)
      if err != nil {
          log.Fatal(err)
      }
      fmt.Printf("解码后用户: %+v\n", decodedUser)
  }
  ```

## 常见面试问题

1. **值接收器和指针接收器的区别？**
   - 值接收器：方法接收结构体的副本，修改不会影响原结构体
   - 指针接收器：方法接收结构体的指针，修改会影响原结构体
   - 指针接收器更高效（避免复制大结构体）
   - 指针接收器可以修改原结构体的状态

2. **结构体字段的可见性规则是什么？**
   - 首字母大写的字段是导出的，可以在包外访问
   - 首字母小写的字段是未导出的，只能在包内访问
   - 这是Go语言的包级封装机制

3. **什么是字段提升(Promotion)？**
   - 当结构体中嵌入了匿名字段时，该匿名字段的导出字段可以直接通过外部结构体访问
   - 这提供了类似继承的功能，但Go不支持传统意义上的继承

4. **Go结构体与其他语言的类有什么区别？**
   - Go没有类，使用结构体和方法替代
   - Go不支持继承，但支持组合（通过嵌套结构体）
   - Go使用接口实现多态，而不是继承
   - Go结构体是值类型，而许多语言中的类实例是引用类型

5. **如何比较两个结构体？**
   - 如果结构体的所有字段都是可比较的，可以使用`==`和`!=`运算符
   - 对于包含不可比较字段（如切片、映射、函数）的结构体，可以使用`reflect.DeepEqual()`
   - 也可以实现自定义的比较方法

6. **结构体的零值是什么？**
   - 结构体的零值是其所有字段都取各自类型的零值
   - 例如，`var p Person`会创建一个Person结构体，其Name为""，Age为0等

7. **如何优化结构体的内存布局？**
   - 按照字段大小从小到大排列，可以减少内存填充
   - 避免在结构体中频繁创建大的临时对象
   - 对于不需要修改的结构体，使用值传递而不是指针传递

## 最佳实践

1. **合理设计结构体**：
   - 结构体应该职责单一，专注于表示某一类数据
   - 使用有意义的字段名
   - 适当使用字段标签

2. **选择合适的接收器类型**：
   - 需要修改结构体状态时使用指针接收器
   - 对于小型结构体，或者只读取数据的方法，可以使用值接收器
   - 为了一致性，同一结构体的所有方法应该使用相同类型的接收器

3. **有效使用嵌套结构体**：
   - 使用嵌套结构体实现组合优于继承
   - 注意字段名冲突问题

4. **内存优化**：
   - 合理排列字段顺序减少内存占用
   - 对于大型结构体，优先使用指针传递

5. **序列化最佳实践**：
   - 使用合适的JSON标签（如omitempty）
   - 对于敏感数据，可以自定义序列化方法
   - 考虑性能需求，选择合适的序列化格式

6. **测试结构体行为**：
   - 编写单元测试验证结构体方法的正确性
   - 使用表驱动测试覆盖多种情况

## 快速入门提示

- 理解结构体的基本概念和声明方式
- 掌握结构体字段的可见性规则
- 学习值接收器和指针接收器的区别和使用场景
- 理解嵌套结构体和字段提升的概念
- 掌握结构体与接口的关系和多态实现
- 学习结构体的内存布局和优化方法
- 了解结构体的序列化和反序列化操作
- 注意结构体的可比较性和零值问题