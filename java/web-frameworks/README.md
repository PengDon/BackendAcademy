# Java Web框架知识点

## 核心概念速查

### 1. Spring Framework
- **特点**：轻量级容器、依赖注入、面向切面编程、模块化设计
- **核心模块**：
  - Core Container：核心容器（IoC容器）
  - AOP：面向切面编程
  - Data Access：数据访问/集成
  - Web：Web应用开发
  - Test：测试支持
- **快速示例**：
  ```java
  // 1. 定义Bean
  public class HelloWorld {
      private String message;
      
      public void setMessage(String message) {
          this.message = message;
      }
      
      public void getMessage() {
          System.out.println("Message: " + message);
      }
  }
  
  // 2. Spring配置文件 (beans.xml)
  /*
  <beans xmlns="http://www.springframework.org/schema/beans"
      xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
      xsi:schemaLocation="http://www.springframework.org/schema/beans
      http://www.springframework.org/schema/beans/spring-beans.xsd">
      
      <bean id="helloWorld" class="com.example.HelloWorld">
          <property name="message" value="Hello Spring"/>
      </bean>
      
  </beans>
  */
  
  // 3. 使用Spring容器
  public class MainApp {
      public static void main(String[] args) {
          ApplicationContext context = 
              new ClassPathXmlApplicationContext("beans.xml");
              
          HelloWorld obj = (HelloWorld) context.getBean("helloWorld");
          obj.getMessage();
      }
  }
  ```

### 2. Spring Boot
- **特点**：自动配置、内嵌服务器、无代码生成、约定优于配置
- **适用场景**：微服务、REST API、快速应用开发
- **快速示例**：
  ```java
  // 1. Spring Boot主应用类
  @SpringBootApplication
  public class DemoApplication {
      public static void main(String[] args) {
          SpringApplication.run(DemoApplication.class, args);
      }
  }
  
  // 2. REST控制器
  @RestController
  public class HelloController {
      
      @GetMapping("/")
      public String hello() {
          return "Hello, Spring Boot!";
      }
      
      @GetMapping("/hello/{name}")
      public String helloName(@PathVariable String name) {
          return "Hello, " + name + "!";
      }
      
      @PostMapping("/data")
      public ResponseEntity<Map<String, String>> processData(@RequestBody Map<String, String> data) {
          Map<String, String> response = new HashMap<>();
          response.put("status", "success");
          response.put("received", data.toString());
          return ResponseEntity.ok(response);
      }
  }
  
  // 3. 配置类
  @Configuration
  public class AppConfig {
      
      @Bean
      public RestTemplate restTemplate() {
          return new RestTemplate();
      }
      
      @Bean
      public CommandLineRunner commandLineRunner(ApplicationContext ctx) {
          return args -> {
              System.out.println("Spring Boot应用启动成功！");
          };
      }
  }
  ```

### 3. Spring MVC
- **特点**：基于MVC设计模式、请求驱动、灵活的控制器设计
- **核心组件**：
  - DispatcherServlet：前端控制器
  - Controller：控制器
  - Model：数据模型
  - ViewResolver：视图解析器
  - View：视图
- **快速示例**：
  ```java
  // 1. 控制器
  @Controller
  public class HelloController {
      
      @RequestMapping(value = "/hello", method = RequestMethod.GET)
      public String hello(Model model) {
          model.addAttribute("message", "Hello Spring MVC");
          return "hello"; // 返回视图名称
      }
      
      @GetMapping("/user/{id}")
      public String getUser(@PathVariable("id") int userId, Model model) {
          // 模拟从数据库获取用户
          User user = new User(userId, "张三", 25);
          model.addAttribute("user", user);
          return "userDetail"; // 返回用户详情视图
      }
      
      @PostMapping("/login")
      public String login(@RequestParam("username") String username,
                         @RequestParam("password") String password,
                         Model model) {
          // 简单的登录验证示例
          if ("admin".equals(username) && "password".equals(password)) {
              model.addAttribute("username", username);
              return "welcome"; // 登录成功页面
          } else {
              model.addAttribute("error", "用户名或密码错误");
              return "login"; // 返回登录页面
          }
      }
  }
  
  // 2. 实体类
  public class User {
      private int id;
      private String name;
      private int age;
      
      // 构造函数、getter和setter
      public User(int id, String name, int age) {
          this.id = id;
          this.name = name;
          this.age = age;
      }
      
      // getter和setter方法...
  }
  ```

### 4. Hibernate
- **特点**：对象关系映射(ORM)框架、自动生成SQL、缓存支持
- **核心概念**：
  - Session：与数据库的会话
  - Transaction：事务管理
  - Query：数据查询
  - Criteria：条件查询
  - Entity：实体类
- **快速示例**：
  ```java
  // 1. 实体类
  @Entity
  @Table(name = "users")
  public class User {
      @Id
      @GeneratedValue(strategy = GenerationType.IDENTITY)
      private int id;
      
      @Column(name = "username", nullable = false, length = 50)
      private String username;
      
      @Column(name = "email", nullable = false, unique = true)
      private String email;
      
      @Column(name = "created_at")
      private Date createdAt;
      
      // getter和setter方法...
  }
  
  // 2. Hibernate配置文件 (hibernate.cfg.xml)
  /*
  <?xml version="1.0" encoding="utf-8"?>
  <!DOCTYPE hibernate-configuration SYSTEM 
  "http://www.hibernate.org/dtd/hibernate-configuration-3.0.dtd">
  
  <hibernate-configuration>
    <session-factory>
      <property name="hibernate.dialect">org.hibernate.dialect.MySQL5InnoDBDialect</property>
      <property name="hibernate.connection.driver_class">com.mysql.jdbc.Driver</property>
      <property name="hibernate.connection.url">jdbc:mysql://localhost:3306/testdb</property>
      <property name="hibernate.connection.username">root</property>
      <property name="hibernate.connection.password">password</property>
      <property name="hibernate.show_sql">true</property>
      <property name="hibernate.hbm2ddl.auto">update</property>
      
      <mapping class="com.example.User"/>
    </session-factory>
  </hibernate-configuration>
  */
  
  // 3. 使用Hibernate操作数据库
  public class HibernateExample {
      public static void main(String[] args) {
          // 创建SessionFactory
          SessionFactory sessionFactory = new Configuration().configure().buildSessionFactory();
          
          // 保存用户
          Session session = sessionFactory.openSession();
          Transaction tx = session.beginTransaction();
          
          User user = new User();
          user.setUsername("张三");
          user.setEmail("zhangsan@example.com");
          user.setCreatedAt(new Date());
          
          session.save(user);
          tx.commit();
          session.close();
          
          // 查询用户
          Session session2 = sessionFactory.openSession();
          User retrievedUser = session2.get(User.class, 1);
          System.out.println("用户名: " + retrievedUser.getUsername());
          session2.close();
          
          sessionFactory.close();
      }
  }
  ```

### 5. Struts2
- **特点**：MVC框架、基于拦截器、约定优于配置、插件架构
- **核心组件**：
  - Action：处理用户请求
  - Interceptor：拦截器
  - ValueStack：值栈
  - Result：结果处理
  - OGNL：对象图导航语言
- **快速示例**：
  ```java
  // 1. Action类
  public class HelloWorldAction extends ActionSupport {
      private String name;
      private String message;
      
      public String execute() {
          setMessage("Hello, " + name + "! Welcome to Struts2");
          return SUCCESS;
      }
      
      // getter和setter方法
      public String getName() {
          return name;
      }
      
      public void setName(String name) {
          this.name = name;
      }
      
      public String getMessage() {
          return message;
      }
      
      public void setMessage(String message) {
          this.message = message;
      }
  }
  
  // 2. struts.xml配置文件
  /*
  <?xml version="1.0" encoding="UTF-8" ?>
  <!DOCTYPE struts PUBLIC
      "-//Apache Software Foundation//DTD Struts Configuration 2.5//EN"
      "http://struts.apache.org/dtds/struts-2.5.dtd">
  
  <struts>
      <package name="default" namespace="/" extends="struts-default">
          <action name="hello" class="com.example.HelloWorldAction" method="execute">
              <result name="success">/hello.jsp</result>
          </action>
      </package>
  </struts>
  */
  
  // 3. JSP视图 (hello.jsp)
  /*
  <%@ page contentType="text/html; charset=UTF-8" %>
  <%@ taglib prefix="s" uri="/struts-tags" %>
  <!DOCTYPE html>
  <html>
  <head>
      <title>Hello World</title>
  </head>
  <body>
      <h1><s:property value="message" /></h1>
  </body>
  </html>
  */
  ```

## 常见面试问题

1. **Spring中的IoC容器是什么？它的工作原理是什么？**
   - IoC（控制反转）容器负责创建和管理对象，以及对象之间的依赖关系
   - 工作原理：
     - 通过XML、注解或Java配置元数据定义Bean
     - 容器在启动时加载这些配置
     - 创建和初始化所有Bean
     - 注入依赖关系
     - 管理Bean的生命周期

2. **Spring中的依赖注入(DI)有哪几种方式？**
   - 构造函数注入：通过构造函数参数注入依赖
   - Setter方法注入：通过Setter方法注入依赖
   - 字段注入：通过字段直接注入依赖（使用@Autowired注解）
   - 接口注入：通过实现特定接口注入依赖（较少使用）

3. **Spring Boot的自动配置原理是什么？**
   - 基于条件注解（@Conditional）实现
   - 扫描classpath下的jar包中的META-INF/spring.factories文件
   - 加载其中定义的自动配置类
   - 根据条件决定是否应用这些配置
   - 通过@EnableAutoConfiguration注解启用自动配置

4. **Spring MVC的请求处理流程是什么？**
   1. 客户端发送请求到DispatcherServlet
   2. DispatcherServlet根据请求URL查找HandlerMapping
   3. HandlerMapping返回HandlerExecutionChain（包含Controller和拦截器）
   4. DispatcherServlet调用HandlerAdapter处理请求
   5. HandlerAdapter调用Controller的方法处理请求
   6. Controller返回ModelAndView对象
   7. DispatcherServlet调用ViewResolver解析视图
   8. ViewResolver返回View对象
   9. DispatcherServlet渲染View并返回响应

5. **Hibernate的缓存机制是什么？**
   - 一级缓存（Session缓存）：会话级别的缓存，默认启用
   - 二级缓存（SessionFactory缓存）：应用级别的缓存，需要手动配置
   - 查询缓存：缓存查询结果集，与二级缓存配合使用
   - 缓存策略：READ_ONLY, NONSTRICT_READ_WRITE, READ_WRITE, TRANSACTIONAL

## 最佳实践

1. **项目结构组织**：
   - 按功能模块组织代码（package-by-feature）
   - 清晰区分控制器、服务、数据访问层
   - 配置文件集中管理

2. **Spring Boot最佳实践**：
   - 使用Spring Initializr快速创建项目
   - 合理使用配置文件（application.yml/properties）
   - 使用profile区分不同环境
   - 避免在控制器中编写业务逻辑

3. **数据库操作最佳实践**：
   - 使用连接池管理数据库连接
   - 合理使用事务管理
   - 避免N+1查询问题
   - 对频繁查询的字段添加索引

4. **安全最佳实践**：
   - 使用Spring Security进行认证和授权
   - 实施CSRF防护
   - 对敏感数据进行加密
   - 定期更新依赖库以修复安全漏洞

5. **性能优化**：
   - 使用缓存减少数据库访问
   - 优化SQL查询
   - 使用异步处理非关键操作
   - 对大文件上传下载使用流处理

6. **日志和监控**：
   - 使用SLF4J作为日志门面
   - 配置适当的日志级别
   - 使用Spring Boot Actuator监控应用
   - 实现请求跟踪日志

## 快速入门提示

- 先学习Spring Framework的基础概念（IoC、AOP）
- 然后学习Spring Boot，快速构建应用
- 掌握Spring MVC的请求处理流程
- 学习如何使用ORM框架（如Hibernate、MyBatis）操作数据库
- 练习构建RESTful API
- 学习Spring Security进行安全配置
- 了解Spring Boot的自动配置机制
- 尝试使用Spring Cloud构建微服务