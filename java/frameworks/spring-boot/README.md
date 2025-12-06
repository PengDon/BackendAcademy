# Spring Boot框架知识点

## 核心概念

Spring Boot是由Pivotal团队提供的全新框架，其设计目的是用来简化新Spring应用的初始搭建以及开发过程。该框架使用了特定的方式来进行配置，从而使开发人员不再需要定义样板化的配置。

Spring Boot的主要特点包括：

- **自动配置**：根据添加的依赖自动配置Spring应用
- **内嵌容器**：直接嵌入Tomcat、Jetty或Undertow等容器
- **无代码生成和XML配置**：通过注解和约定优于配置的方式减少配置
- **提供生产就绪的功能**：如指标监控、健康检查和外部配置
- **快速开发**：可以快速创建独立运行的Spring应用
- **Spring生态系统集成**：无缝集成Spring Framework、Spring Data、Spring Security等

## 快速入门

### 创建Spring Boot项目

#### 使用Spring Initializr

1. 访问 [Spring Initializr](https://start.spring.io/)
2. 选择项目类型（Maven/Gradle）、语言（Java/Kotlin/Groovy）、Spring Boot版本
3. 填写项目元数据（Group、Artifact等）
4. 添加依赖（如Web、JPA、MySQL等）
5. 点击"Generate"下载项目

#### 使用IDE创建

**IntelliJ IDEA**：
- 选择 File -> New -> Project...
- 选择 Spring Initializr
- 配置项目信息和依赖
- 完成创建

**Eclipse**：
- 安装Spring Tools 4插件
- 选择 File -> New -> Spring Starter Project
- 配置项目信息和依赖
- 完成创建

### 基本项目结构

```
my-spring-boot-project/
├── src/
│   ├── main/
│   │   ├── java/com/example/demo/
│   │   │   ├── DemoApplication.java    # 应用入口
│   │   │   ├── controller/             # 控制器
│   │   │   ├── service/                # 业务层
│   │   │   ├── repository/             # 数据访问层
│   │   │   └── model/                  # 数据模型
│   │   └── resources/
│   │       ├── application.properties  # 应用配置
│   │       ├── static/                 # 静态资源
│   │       └── templates/              # 模板文件
│   └── test/                           # 测试代码
└── pom.xml                             # Maven配置
```

### 应用入口类

```java
package com.example.demo;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class DemoApplication {

    public static void main(String[] args) {
        SpringApplication.run(DemoApplication.class, args);
    }

}
```

### 控制器示例

```java
package com.example.demo.controller;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class HelloController {

    @GetMapping("/hello")
    public String hello() {
        return "Hello, Spring Boot!";
    }
}
```

## 核心注解

### @SpringBootApplication

这是Spring Boot应用的核心注解，它是一个组合注解，包含了以下三个注解：

- `@Configuration`：标记该类为配置类
- `@EnableAutoConfiguration`：启用Spring Boot的自动配置机制
- `@ComponentScan`：启用组件扫描，自动发现和注册Bean

```java
@SpringBootApplication
public class Application {
    // ...
}
```

### @EnableAutoConfiguration

启用Spring Boot的自动配置功能，它会自动根据类路径中的jar包依赖和各种属性配置来推断和配置Bean。

```java
@Configuration
@EnableAutoConfiguration
@ComponentScan
public class Application {
    // ...
}
```

### @ConfigurationProperties

将外部配置映射到Java类中，可以通过前缀来指定配置的名称空间。

```java
@Component
@ConfigurationProperties(prefix = "my.app")
public class AppConfig {
    private String name;
    private String version;
    // getters and setters
}
```

### @Conditional

根据特定条件来控制Bean的创建，Spring Boot提供了多种条件注解：

- `@ConditionalOnBean`：当容器中存在指定Bean时
- `@ConditionalOnMissingBean`：当容器中不存在指定Bean时
- `@ConditionalOnClass`：当类路径中存在指定类时
- `@ConditionalOnMissingClass`：当类路径中不存在指定类时
- `@ConditionalOnProperty`：当指定的属性有指定的值时
- `@ConditionalOnResource`：当类路径中存在指定资源时
- `@ConditionalOnWebApplication`：当是Web应用时
- `@ConditionalOnNotWebApplication`：当不是Web应用时

### @RestController

组合了`@Controller`和`@ResponseBody`，用于创建RESTful API。

```java
@RestController
public class UserController {
    // ...
}
```

### @GetMapping、@PostMapping等

HTTP方法特定的控制器方法注解，简化了@RequestMapping的使用：

- `@GetMapping`：处理GET请求
- `@PostMapping`：处理POST请求
- `@PutMapping`：处理PUT请求
- `@DeleteMapping`：处理DELETE请求
- `@PatchMapping`：处理PATCH请求

## 配置管理

### application.properties配置

Spring Boot应用默认从`application.properties`或`application.yml`文件加载配置。

```properties
# 服务器配置
server.port=8080
server.servlet.context-path=/app

# 数据库配置
spring.datasource.url=jdbc:mysql://localhost:3306/mydb
spring.datasource.username=root
spring.datasource.password=password
spring.datasource.driver-class-name=com.mysql.cj.jdbc.Driver

# JPA配置
spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true

# 自定义配置
my.app.name=My Application
my.app.version=1.0.0
```

### YAML配置

YAML格式的配置文件可读性更好，支持层级结构：

```yaml
server:
  port: 8080
  servlet:
    context-path: /app

spring:
  datasource:
    url: jdbc:mysql://localhost:3306/mydb
    username: root
    password: password
    driver-class-name: com.mysql.cj.jdbc.Driver
  jpa:
    hibernate:
      ddl-auto: update
    show-sql: true

my:
  app:
    name: My Application
    version: 1.0.0
```

### 多环境配置

Spring Boot支持多环境配置，可以创建不同的配置文件：

- `application.properties`：默认配置
- `application-dev.properties`：开发环境配置
- `application-test.properties`：测试环境配置
- `application-prod.properties`：生产环境配置

激活特定环境：

1. 在`application.properties`中设置：
   ```properties
   spring.profiles.active=dev
   ```

2. 通过命令行参数：
   ```
   java -jar myapp.jar --spring.profiles.active=prod
   ```

3. 通过环境变量：
   ```
   SPRING_PROFILES_ACTIVE=test java -jar myapp.jar
   ```

### 外部化配置优先级

Spring Boot加载配置的优先级（从高到低）：

1. 命令行参数
2. 来自java:comp/env的JNDI属性
3. Java系统属性（System.getProperties()）
4. 操作系统环境变量
5. RandomValuePropertySource配置的random.*属性值
6. 应用程序以外的application-{profile}.properties或application.yml文件
7. 应用程序以内的application-{profile}.properties或application.yml文件
8. 应用程序以外的application.properties或application.yml文件
9. 应用程序以内的application.properties或application.yml文件
10. @PropertySource注解加载的配置
11. 默认属性（SpringApplication.setDefaultProperties）

## 自动配置原理

Spring Boot的自动配置是其核心特性之一，它通过以下机制工作：

1. **@EnableAutoConfiguration注解**：启用自动配置功能
2. **SpringFactoriesLoader**：加载classpath下的META-INF/spring.factories文件中的自动配置类
3. **条件注解**：根据特定条件决定是否应用自动配置

### spring.factories文件

Spring Boot在启动时会扫描所有jar包中的META-INF/spring.factories文件，加载其中配置的自动配置类：

```properties
# spring.factories示例
org.springframework.boot.autoconfigure.EnableAutoConfiguration=
org.springframework.boot.autoconfigure.jdbc.DataSourceAutoConfiguration,
org.springframework.boot.autoconfigure.orm.jpa.HibernateJpaAutoConfiguration,
org.springframework.boot.autoconfigure.web.servlet.WebMvcAutoConfiguration
```

### 自定义自动配置

创建自定义的自动配置类：

```java
@Configuration
@ConditionalOnClass(MyService.class)
@ConditionalOnProperty(prefix = "my.service", name = "enabled", havingValue = "true")
public class MyServiceAutoConfiguration {

    @Bean
    @ConditionalOnMissingBean
    public MyService myService() {
        return new MyServiceImpl();
    }
}
```

然后在META-INF/spring.factories文件中注册：

```properties
org.springframework.boot.autoconfigure.EnableAutoConfiguration=
com.example.autoconfigure.MyServiceAutoConfiguration
```

## Spring Boot Starters

Spring Boot Starters是一系列依赖描述符的集合，它可以帮助我们快速添加所需的依赖。

### 常用Starters

- **spring-boot-starter-web**：Web开发，包含Tomcat和Spring MVC
- **spring-boot-starter-data-jpa**：JPA数据访问，包含Hibernate
- **spring-boot-starter-data-mongodb**：MongoDB数据访问
- **spring-boot-starter-data-redis**：Redis数据访问
- **spring-boot-starter-security**：Spring Security安全框架
- **spring-boot-starter-test**：测试依赖，包含JUnit、Mockito等
- **spring-boot-starter-actuator**：应用监控和管理
- **spring-boot-starter-cache**：缓存支持
- **spring-boot-starter-mail**：邮件支持
- **spring-boot-starter-aop**：面向切面编程支持

### 自定义Starter

创建自定义的Spring Boot Starter需要遵循以下命名约定：

- 官方Starter：`spring-boot-starter-{name}`
- 第三方Starter：`{name}-spring-boot-starter`

创建步骤：

1. 创建自动配置类
2. 创建属性配置类
3. 创建spring.factories文件
4. 打包发布

## Web开发

### RESTful API开发

```java
@RestController
@RequestMapping("/api/users")
public class UserController {
    
    @Autowired
    private UserService userService;
    
    @GetMapping
    public List<User> getAllUsers() {
        return userService.findAll();
    }
    
    @GetMapping("/{id}")
    public ResponseEntity<User> getUserById(@PathVariable Long id) {
        return userService.findById(id)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }
    
    @PostMapping
    public User createUser(@RequestBody User user) {
        return userService.save(user);
    }
    
    @PutMapping("/{id}")
    public ResponseEntity<User> updateUser(@PathVariable Long id, @RequestBody User user) {
        return userService.findById(id)
                .map(existingUser -> {
                    user.setId(id);
                    return ResponseEntity.ok(userService.save(user));
                })
                .orElse(ResponseEntity.notFound().build());
    }
    
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> deleteUser(@PathVariable Long id) {
        return userService.findById(id)
                .map(user -> {
                    userService.deleteById(id);
                    return ResponseEntity.ok().<Void>build();
                })
                .orElse(ResponseEntity.notFound().build());
    }
}
```

### 请求参数处理

```java
@RestController
@RequestMapping("/api/products")
public class ProductController {
    
    @GetMapping
    public List<Product> getProducts(
            @RequestParam(required = false) String name,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "10") int size) {
        // 实现分页查询
        return productService.findProducts(name, page, size);
    }
    
    @GetMapping("/filter")
    public List<Product> filterProducts(@RequestParam Map<String, String> filters) {
        // 使用Map接收所有查询参数
        return productService.filterProducts(filters);
    }
    
    @GetMapping("/search")
    public List<Product> searchProducts(ProductSearchCriteria criteria) {
        // 使用对象接收查询参数
        return productService.searchProducts(criteria);
    }
}
```

### 异常处理

```java
@ControllerAdvice
public class GlobalExceptionHandler {
    
    @ExceptionHandler(ResourceNotFoundException.class)
    public ResponseEntity<?> handleResourceNotFound(ResourceNotFoundException ex) {
        ErrorDetails errorDetails = new ErrorDetails(
                HttpStatus.NOT_FOUND.value(),
                ex.getMessage(),
                LocalDateTime.now());
        return new ResponseEntity<>(errorDetails, HttpStatus.NOT_FOUND);
    }
    
    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ResponseEntity<?> handleValidationErrors(MethodArgumentNotValidException ex) {
        List<String> errors = ex.getBindingResult().getFieldErrors()
                .stream()
                .map(DefaultMessageSourceResolvable::getDefaultMessage)
                .collect(Collectors.toList());
        
        ErrorDetails errorDetails = new ErrorDetails(
                HttpStatus.BAD_REQUEST.value(),
                "Validation Error",
                errors,
                LocalDateTime.now());
        return new ResponseEntity<>(errorDetails, HttpStatus.BAD_REQUEST);
    }
    
    @ExceptionHandler(Exception.class)
    public ResponseEntity<?> handleGenericException(Exception ex) {
        ErrorDetails errorDetails = new ErrorDetails(
                HttpStatus.INTERNAL_SERVER_ERROR.value(),
                "An unexpected error occurred",
                LocalDateTime.now());
        return new ResponseEntity<>(errorDetails, HttpStatus.INTERNAL_SERVER_ERROR);
    }
}
```

## 数据访问

### Spring Data JPA

```java
// 实体类
@Entity
@Table(name = "users")
public class User {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    private String username;
    private String email;
    private String password;
    
    // getters and setters
}

// Repository接口
public interface UserRepository extends JpaRepository<User, Long> {
    Optional<User> findByUsername(String username);
    List<User> findByEmailContaining(String email);
    boolean existsByUsername(String username);
    
    @Query("SELECT u FROM User u WHERE u.username LIKE %:keyword% OR u.email LIKE %:keyword%")
    List<User> searchByKeyword(@Param("keyword") String keyword);
}

// Service实现
@Service
@Transactional
public class UserServiceImpl implements UserService {
    
    @Autowired
    private UserRepository userRepository;
    
    @Override
    public List<User> findAll() {
        return userRepository.findAll();
    }
    
    @Override
    public Optional<User> findById(Long id) {
        return userRepository.findById(id);
    }
    
    @Override
    public User save(User user) {
        return userRepository.save(user);
    }
    
    @Override
    public void deleteById(Long id) {
        userRepository.deleteById(id);
    }
}
```

### Spring Data Redis

```java
// 配置类
@Configuration
@EnableCaching
public class RedisConfig {
    
    @Bean
    public RedisTemplate<String, Object> redisTemplate(RedisConnectionFactory factory) {
        RedisTemplate<String, Object> template = new RedisTemplate<>();
        template.setConnectionFactory(factory);
        
        // 使用Jackson2JsonRedisSerializer来序列化和反序列化Redis的value值
        Jackson2JsonRedisSerializer<Object> serializer = new Jackson2JsonRedisSerializer<>(Object.class);
        
        ObjectMapper mapper = new ObjectMapper();
        mapper.setVisibility(PropertyAccessor.ALL, JsonAutoDetect.Visibility.ANY);
        mapper.enableDefaultTyping(ObjectMapper.DefaultTyping.NON_FINAL);
        serializer.setObjectMapper(mapper);
        
        template.setValueSerializer(serializer);
        template.setKeySerializer(new StringRedisSerializer());
        template.afterPropertiesSet();
        
        return template;
    }
}

// 使用示例
@Service
public class ProductService {
    
    @Autowired
    private RedisTemplate<String, Object> redisTemplate;
    
    @Value("${redis.key.prefix.product}")
    private String productKeyPrefix;
    
    public void cacheProduct(Product product) {
        String key = productKeyPrefix + product.getId();
        redisTemplate.opsForValue().set(key, product, 1, TimeUnit.HOURS);
    }
    
    public Optional<Product> getProductFromCache(Long id) {
        String key = productKeyPrefix + id;
        Product product = (Product) redisTemplate.opsForValue().get(key);
        return Optional.ofNullable(product);
    }
    
    public void removeProductFromCache(Long id) {
        String key = productKeyPrefix + id;
        redisTemplate.delete(key);
    }
}
```

### MongoDB集成

```java
// 实体类
@Document(collection = "products")
public class Product {
    @Id
    private String id;
    
    private String name;
    private BigDecimal price;
    private String description;
    
    // getters and setters
}

// Repository接口
public interface ProductRepository extends MongoRepository<Product, String> {
    List<Product> findByNameContaining(String name);
    List<Product> findByPriceBetween(BigDecimal min, BigDecimal max);
    
    @Query("{ 'name' : { $regex: ?0, $options: 'i' } }")
    List<Product> searchByNameRegex(String keyword);
}
```

## 安全配置

### Spring Security基础配置

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig extends WebSecurityConfigurerAdapter {
    
    @Autowired
    private UserDetailsService userDetailsService;
    
    @Override
    protected void configure(HttpSecurity http) throws Exception {
        http
            .authorizeRequests()
                .antMatchers("/", "/home", "/register", "/css/**", "/js/**").permitAll()
                .antMatchers("/admin/**").hasRole("ADMIN")
                .anyRequest().authenticated()
                .and()
            .formLogin()
                .loginPage("/login")
                .permitAll()
                .and()
            .logout()
                .permitAll()
                .and()
            .csrf().disable();
    }
    
    @Override
    protected void configure(AuthenticationManagerBuilder auth) throws Exception {
        auth.userDetailsService(userDetailsService)
            .passwordEncoder(passwordEncoder());
    }
    
    @Bean
    public PasswordEncoder passwordEncoder() {
        return new BCryptPasswordEncoder();
    }
}
```

### JWT认证配置

```java
@Configuration
@EnableWebSecurity
@EnableGlobalMethodSecurity(prePostEnabled = true)
public class SecurityConfig extends WebSecurityConfigurerAdapter {
    
    @Autowired
    private UserDetailsService userDetailsService;
    
    @Autowired
    private JwtAuthenticationEntryPoint unauthorizedHandler;
    
    @Bean
    public JwtAuthenticationFilter jwtAuthenticationFilter() {
        return new JwtAuthenticationFilter();
    }
    
    @Override
    protected void configure(HttpSecurity http) throws Exception {
        http
            .cors().and().csrf().disable()
            .exceptionHandling().authenticationEntryPoint(unauthorizedHandler).and()
            .sessionManagement().sessionCreationPolicy(SessionCreationPolicy.STATELESS).and()
            .authorizeRequests()
                .antMatchers("/api/auth/**").permitAll()
                .antMatchers("/api/test/**").permitAll()
                .anyRequest().authenticated();
        
        // 添加JWT过滤器
        http.addFilterBefore(jwtAuthenticationFilter(), UsernamePasswordAuthenticationFilter.class);
    }
    
    @Override
    protected void configure(AuthenticationManagerBuilder auth) throws Exception {
        auth.userDetailsService(userDetailsService)
            .passwordEncoder(passwordEncoder());
    }
    
    @Bean
    public PasswordEncoder passwordEncoder() {
        return new BCryptPasswordEncoder();
    }
    
    @Bean
    @Override
    public AuthenticationManager authenticationManagerBean() throws Exception {
        return super.authenticationManagerBean();
    }
}
```

## 测试

### 单元测试

```java
@SpringBootTest
public class UserServiceTest {
    
    @MockBean
    private UserRepository userRepository;
    
    @Autowired
    private UserService userService;
    
    @Test
    public void whenFindAll_thenReturnUserList() {
        // 准备数据
        User user = new User();
        user.setId(1L);
        user.setUsername("testuser");
        user.setEmail("test@example.com");
        
        List<User> expectedUsers = Arrays.asList(user);
        
        // 模拟Repository行为
        when(userRepository.findAll()).thenReturn(expectedUsers);
        
        // 测试Service方法
        List<User> actualUsers = userService.findAll();
        
        // 断言结果
        assertEquals(expectedUsers.size(), actualUsers.size());
        assertEquals(expectedUsers.get(0).getUsername(), actualUsers.get(0).getUsername());
        
        // 验证Repository方法被调用
        verify(userRepository, times(1)).findAll();
    }
    
    @Test
    public void whenFindById_thenReturnUser() {
        // 测试代码
    }
    
    @Test
    public void whenSave_thenReturnSavedUser() {
        // 测试代码
    }
}
```

### Web测试

```java
@SpringBootTest
@AutoConfigureMockMvc
public class UserControllerTest {
    
    @Autowired
    private MockMvc mockMvc;
    
    @MockBean
    private UserService userService;
    
    @Test
    public void whenGetAllUsers_thenReturnJsonArray() throws Exception {
        // 准备数据
        User user = new User();
        user.setId(1L);
        user.setUsername("testuser");
        user.setEmail("test@example.com");
        
        List<User> users = Arrays.asList(user);
        
        // 模拟Service行为
        when(userService.findAll()).thenReturn(users);
        
        // 执行HTTP请求
        mockMvc.perform(get("/api/users")
                .contentType(MediaType.APPLICATION_JSON))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$", hasSize(1)))
                .andExpect(jsonPath("$[0].username", is(user.getUsername())));
    }
    
    @Test
    public void whenCreateUser_thenReturnCreatedUser() throws Exception {
        // 准备数据
        User user = new User();
        user.setUsername("newuser");
        user.setEmail("new@example.com");
        
        User savedUser = new User();
        savedUser.setId(1L);
        savedUser.setUsername(user.getUsername());
        savedUser.setEmail(user.getEmail());
        
        // 模拟Service行为
        when(userService.save(any(User.class))).thenReturn(savedUser);
        
        // 执行HTTP请求
        mockMvc.perform(post("/api/users")
                .contentType(MediaType.APPLICATION_JSON)
                .content(asJsonString(user)))
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.id", is(1)))
                .andExpect(jsonPath("$.username", is(user.getUsername())));
    }
    
    // 辅助方法：将对象转换为JSON字符串
    private static String asJsonString(final Object obj) {
        try {
            return new ObjectMapper().writeValueAsString(obj);
        } catch (Exception e) {
            throw new RuntimeException(e);
        }
    }
}
```

## 监控与管理

### Spring Boot Actuator

Spring Boot Actuator提供了生产环境中应用监控和管理的功能。

#### 添加依赖

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-actuator</artifactId>
</dependency>
```

#### 基本配置

```properties
# 开启所有端点
management.endpoints.web.exposure.include=*

# 开启健康检查详细信息
management.endpoint.health.show-details=always

# 开启Metrics收集
management.endpoint.metrics.enabled=true
```

#### 常用端点

- `/actuator/health`：健康检查信息
- `/actuator/info`：应用信息
- `/actuator/metrics`：应用指标
- `/actuator/env`：环境变量
- `/actuator/configprops`：配置属性
- `/actuator/loggers`：日志配置
- `/actuator/threaddump`：线程转储
- `/actuator/heapdump`：堆转储
- `/actuator/shutdown`：关闭应用（默认禁用）

### Prometheus和Grafana集成

```xml
<!-- 添加Prometheus依赖 -->
<dependency>
    <groupId>io.micrometer</groupId>
    <artifactId>micrometer-registry-prometheus</artifactId>
</dependency>
```

```properties
# 配置Prometheus
management.endpoints.web.exposure.include=health,info,prometheus
management.metrics.export.prometheus.enabled=true
```

## 打包与部署

### 打包为JAR文件

使用Maven打包：

```bash
mvn clean package
```

或使用Gradle打包：

```bash
gradle clean build
```

### 打包为WAR文件

1. 修改`pom.xml`中的打包类型：

```xml
<packaging>war</packaging>
```

2. 配置内嵌容器为provided：

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-tomcat</artifactId>
    <scope>provided</scope>
</dependency>
```

3. 修改应用入口类，继承`SpringBootServletInitializer`：

```java
@SpringBootApplication
public class DemoApplication extends SpringBootServletInitializer {

    @Override
    protected SpringApplicationBuilder configure(SpringApplicationBuilder application) {
        return application.sources(DemoApplication.class);
    }

    public static void main(String[] args) {
        SpringApplication.run(DemoApplication.class, args);
    }
}
```

### Docker部署

创建Dockerfile：

```dockerfile
FROM openjdk:11-jre-slim

WORKDIR /app

COPY target/*.jar app.jar

EXPOSE 8080

ENTRYPOINT ["java", "-jar", "app.jar"]
```

构建Docker镜像：

```bash
docker build -t my-spring-boot-app .
```

运行Docker容器：

```bash
docker run -p 8080:8080 my-spring-boot-app
```

## 常见面试问题

1. **Spring Boot是什么？它的主要特点是什么？**
   - Spring Boot是一个用于简化Spring应用开发的框架，它使用约定优于配置的理念，提供了自动配置、内嵌容器等特性，使开发者能够快速创建生产级别的应用。
   - 主要特点：自动配置、内嵌容器、无XML配置、生产就绪的功能、快速开发、生态系统集成。

2. **Spring Boot的核心注解有哪些？**
   - `@SpringBootApplication`：核心注解，包含`@Configuration`、`@EnableAutoConfiguration`和`@ComponentScan`
   - `@EnableAutoConfiguration`：启用自动配置
   - `@ConfigurationProperties`：绑定配置属性
   - `@Conditional`：条件配置
   - `@RestController`：REST控制器

3. **Spring Boot的自动配置原理是什么？**
   - Spring Boot通过`@EnableAutoConfiguration`注解启用自动配置，然后使用`SpringFactoriesLoader`加载classpath下所有jar包中的META-INF/spring.factories文件中的自动配置类，最后通过条件注解决定哪些配置需要应用。

4. **Spring Boot的启动流程是怎样的？**
   - 加载主配置类，解析@SpringBootApplication注解
   - 创建SpringApplication实例
   - 调用run()方法
   - 准备环境（加载配置文件、环境变量等）
   - 创建ApplicationContext（应用上下文）
   - 刷新上下文（加载Bean、执行初始化等）
   - 执行CommandLineRunner和ApplicationRunner
   - 应用启动完成

5. **Spring Boot Starters是什么？**
   - Starters是一系列依赖描述符的集合，它可以帮助开发者快速添加所需的依赖，而不需要手动指定版本号和相关依赖。

6. **Spring Boot配置文件有哪些格式？有什么区别？**
   - 有两种格式：properties和yml/yaml
   - properties是键值对格式，结构简单；yml是层级结构，可读性更好
   - yml格式对缩进有严格要求

7. **Spring Boot如何实现多环境配置？**
   - 使用不同的配置文件：application-{profile}.properties/yml
   - 通过spring.profiles.active属性激活特定环境
   - 可以通过配置文件、命令行参数、环境变量等方式设置

8. **Spring Boot如何配置数据源？**
   - 通过spring.datasource.*属性配置
   - 可以使用内嵌数据库，如H2、HSQLDB
   - 可以配置外部数据库，如MySQL、PostgreSQL等
   - 支持连接池配置，如HikariCP、Tomcat JDBC等

9. **Spring Boot如何实现缓存？**
   - 通过@EnableCaching注解启用缓存
   - 使用@Cacheable、@CachePut、@CacheEvict等注解进行缓存操作
   - 支持多种缓存实现，如ConcurrentMap、Redis、EhCache等

10. **Spring Boot的Actuator是什么？有什么作用？**
    - Actuator是Spring Boot提供的生产环境应用监控和管理功能
    - 提供了健康检查、指标收集、配置查看、日志管理等功能
    - 可以通过HTTP端点或JMX方式访问

## 最佳实践

1. **使用Spring Initializr创建项目**
   - 使用Spring Initializr可以快速创建符合最佳实践的项目结构
   - 可以选择所需的依赖，避免手动添加可能导致的版本冲突

2. **遵循分层架构**
   - 控制层（Controller）：处理HTTP请求
   - 服务层（Service）：实现业务逻辑
   - 数据访问层（Repository）：与数据库交互
   - 数据模型层（Model/Entity）：定义数据结构

3. **合理使用注解**
   - 使用@ConfigurationProperties绑定配置，而不是@Value
   - 使用@RestController创建RESTful API
   - 使用@Service和@Repository标记业务组件

4. **配置管理**
   - 使用多环境配置文件区分开发、测试、生产环境
   - 敏感信息（如密码、密钥）不硬编码在配置文件中
   - 使用Spring Cloud Config实现配置集中管理（微服务环境）

5. **错误处理**
   - 使用@ControllerAdvice全局处理异常
   - 提供统一的错误响应格式
   - 适当记录错误日志

6. **日志管理**
   - 使用SLF4J作为日志门面
   - 根据环境配置不同的日志级别
   - 生产环境中避免记录敏感信息

7. **安全配置**
   - 实现适当的认证和授权机制
   - 密码加密存储
   - 防止常见的安全漏洞（如CSRF、XSS等）

8. **监控和运维**
   - 启用Spring Boot Actuator进行应用监控
   - 配置适当的健康检查端点
   - 实现必要的指标收集

9. **性能优化**
   - 使用连接池优化数据库访问
   - 合理使用缓存减少数据库查询
   - 避免不必要的对象创建

10. **测试策略**
    - 编写单元测试覆盖核心业务逻辑
    - 编写集成测试验证组件间交互
    - 使用Mock对象隔离被测组件

## 快速入门提示

1. **从小项目开始**
   - 先创建一个简单的Spring Boot项目，熟悉基本配置和开发流程
   - 逐步添加功能和依赖，理解它们的作用

2. **学习Spring Boot自动配置**
   - 查看Spring Boot提供的自动配置类，理解它们的作用
   - 学习如何自定义自动配置

3. **熟悉Spring Boot Starters**
   - 了解常用的Starters及其功能
   - 学会如何创建自定义Starter

4. **掌握Spring Boot CLI**
   - 学习使用Spring Boot CLI快速原型开发
   - 使用CLI运行Groovy脚本

5. **使用Spring Boot DevTools**
   - 添加spring-boot-devtools依赖，实现热部署
   - 提高开发效率