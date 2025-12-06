# Spring MVC框架知识点

## 核心概念

Spring MVC是Spring框架的Web层实现，它基于MVC（Model-View-Controller）设计模式，用于开发灵活、松耦合的Web应用程序。Spring MVC提供了一个清晰的请求处理流程，并集成了Spring框架的依赖注入功能。

Spring MVC的主要特点包括：

- **灵活的配置**：支持XML配置和基于注解的配置
- **强大的URL映射**：支持复杂的URL模式和RESTful风格
- **数据绑定**：自动将请求参数绑定到Java对象
- **视图解析**：支持多种视图技术，如JSP、Thymeleaf、FreeMarker等
- **拦截器机制**：提供请求前和请求后的处理功能
- **国际化支持**：内置国际化和本地化功能
- **文件上传**：简化文件上传功能的实现
- **与Spring框架无缝集成**：利用Spring的依赖注入和AOP功能

## MVC设计模式

MVC（Model-View-Controller）是一种软件架构模式，将应用分为三个主要组件：

1. **Model（模型）**：应用的业务逻辑和数据层，处理数据和业务规则
2. **View（视图）**：用户界面，负责展示数据给用户
3. **Controller（控制器）**：处理用户输入，协调Model和View之间的交互

在Spring MVC中：
- **Model**：通常是Service层和DAO层的组件，以及领域对象（POJO）
- **View**：JSP、Thymeleaf模板等
- **Controller**：使用@Controller注解标记的类，处理HTTP请求

## Spring MVC工作流程

1. **用户发送HTTP请求**：用户在浏览器中输入URL或点击链接
2. **DispatcherServlet接收请求**：作为前端控制器，接收所有请求
3. **HandlerMapping确定处理器**：根据URL映射找到对应的Controller方法
4. **HandlerAdapter调用处理器**：调用找到的Controller方法
5. **Controller处理请求**：执行业务逻辑，返回ModelAndView对象
6. **ViewResolver解析视图**：根据视图名称解析为具体的视图实现
7. **View渲染**：将模型数据渲染到视图中
8. **返回响应给用户**：将渲染后的视图作为HTTP响应返回给用户

## 配置Spring MVC

### 基于XML的配置

**web.xml**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<web-app xmlns="http://java.sun.com/xml/ns/javaee"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://java.sun.com/xml/ns/javaee http://java.sun.com/xml/ns/javaee/web-app_3_0.xsd"
         version="3.0">

    <!-- 配置DispatcherServlet -->
    <servlet>
        <servlet-name>dispatcher</servlet-name>
        <servlet-class>org.springframework.web.servlet.DispatcherServlet</servlet-class>
        <init-param>
            <param-name>contextConfigLocation</param-name>
            <param-value>/WEB-INF/spring-mvc.xml</param-value>
        </init-param>
        <load-on-startup>1</load-on-startup>
    </servlet>

    <servlet-mapping>
        <servlet-name>dispatcher</servlet-name>
        <url-pattern>/</url-pattern>
    </servlet-mapping>

    <!-- 配置CharacterEncodingFilter -->
    <filter>
        <filter-name>encodingFilter</filter-name>
        <filter-class>org.springframework.web.filter.CharacterEncodingFilter</filter-class>
        <init-param>
            <param-name>encoding</param-name>
            <param-value>UTF-8</param-value>
        </init-param>
        <init-param>
            <param-name>forceEncoding</param-name>
            <param-value>true</param-value>
        </init-param>
    </filter>
    <filter-mapping>
        <filter-name>encodingFilter</filter-name>
        <url-pattern>/*</url-pattern>
    </filter-mapping>
</web-app>
```

**spring-mvc.xml**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans xmlns="http://www.springframework.org/schema/beans"
       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
       xmlns:context="http://www.springframework.org/schema/context"
       xmlns:mvc="http://www.springframework.org/schema/mvc"
       xsi:schemaLocation="http://www.springframework.org/schema/beans
        http://www.springframework.org/schema/beans/spring-beans.xsd
        http://www.springframework.org/schema/context
        http://www.springframework.org/schema/context/spring-context.xsd
        http://www.springframework.org/schema/mvc
        http://www.springframework.org/schema/mvc/spring-mvc.xsd">

    <!-- 启用组件扫描 -->
    <context:component-scan base-package="com.example.controller" />

    <!-- 启用MVC注解驱动 -->
    <mvc:annotation-driven />

    <!-- 配置视图解析器 -->
    <bean class="org.springframework.web.servlet.view.InternalResourceViewResolver">
        <property name="prefix" value="/WEB-INF/views/" />
        <property name="suffix" value=".jsp" />
    </bean>

    <!-- 配置静态资源处理 -->
    <mvc:resources mapping="/resources/**" location="/resources/" />
    <mvc:default-servlet-handler />
</beans>
```

### 基于Java的配置

```java
// WebAppInitializer.java - 替代web.xml
public class WebAppInitializer implements WebApplicationInitializer {

    @Override
    public void onStartup(ServletContext servletContext) throws ServletException {
        // 创建WebApplicationContext
        AnnotationConfigWebApplicationContext context = new AnnotationConfigWebApplicationContext();
        context.register(SpringMvcConfig.class);
        
        // 注册DispatcherServlet
        ServletRegistration.Dynamic dispatcher = servletContext.addServlet("dispatcher", new DispatcherServlet(context));
        dispatcher.setLoadOnStartup(1);
        dispatcher.addMapping("/");
        
        // 注册CharacterEncodingFilter
        FilterRegistration.Dynamic encodingFilter = servletContext.addFilter("encodingFilter", new CharacterEncodingFilter());
        encodingFilter.setInitParameter("encoding", "UTF-8");
        encodingFilter.setInitParameter("forceEncoding", "true");
        encodingFilter.addMappingForUrlPatterns(null, true, "/*");
    }
}

// SpringMvcConfig.java - 替代spring-mvc.xml
@Configuration
@EnableWebMvc
@ComponentScan(basePackages = { "com.example.controller" })
public class SpringMvcConfig implements WebMvcConfigurer {
    
    // 配置视图解析器
    @Bean
    public ViewResolver viewResolver() {
        InternalResourceViewResolver resolver = new InternalResourceViewResolver();
        resolver.setPrefix("/WEB-INF/views/");
        resolver.setSuffix(".jsp");
        return resolver;
    }
    
    // 配置静态资源处理
    @Override
    public void addResourceHandlers(ResourceHandlerRegistry registry) {
        registry.addResourceHandler("/resources/**").addResourceLocations("/resources/");
    }
    
    // 配置消息转换器
    @Override
    public void configureMessageConverters(List<HttpMessageConverter<?>> converters) {
        converters.add(new MappingJackson2HttpMessageConverter());
    }
}
```

## 控制器（Controller）

### 基本控制器

```java
@Controller
public class HomeController {
    
    @RequestMapping("/")
    public String home() {
        return "home"; // 返回视图名称
    }
    
    @RequestMapping("/about")
    public String about() {
        return "about"; // 返回视图名称
    }
}
```

### 带方法的控制器

```java
@Controller
@RequestMapping("/users")
public class UserController {
    
    @Autowired
    private UserService userService;
    
    @RequestMapping(method = RequestMethod.GET)
    public String listUsers(Model model) {
        model.addAttribute("users", userService.findAllUsers());
        return "user/list"; // 返回用户列表视图
    }
    
    @RequestMapping(value = "/new", method = RequestMethod.GET)
    public String newUser(Model model) {
        model.addAttribute("user", new User());
        return "user/form"; // 返回用户表单视图
    }
    
    @RequestMapping(value = "/save", method = RequestMethod.POST)
    public String saveUser(@ModelAttribute("user") User user) {
        userService.saveUser(user);
        return "redirect:/users"; // 重定向到用户列表页面
    }
    
    @RequestMapping(value = "/{id}", method = RequestMethod.GET)
    public String viewUser(@PathVariable("id") Long id, Model model) {
        model.addAttribute("user", userService.findById(id));
        return "user/view"; // 返回用户详情视图
    }
    
    @RequestMapping(value = "/{id}/edit", method = RequestMethod.GET)
    public String editUser(@PathVariable("id") Long id, Model model) {
        model.addAttribute("user", userService.findById(id));
        return "user/form"; // 返回用户编辑表单视图
    }
    
    @RequestMapping(value = "/{id}/delete", method = RequestMethod.POST)
    public String deleteUser(@PathVariable("id") Long id) {
        userService.deleteUser(id);
        return "redirect:/users"; // 重定向到用户列表页面
    }
}
```

### REST控制器

```java
@RestController
@RequestMapping("/api/users")
public class UserRestController {
    
    @Autowired
    private UserService userService;
    
    @GetMapping
    public List<User> getAllUsers() {
        return userService.findAllUsers();
    }
    
    @GetMapping("/{id}")
    public ResponseEntity<User> getUserById(@PathVariable Long id) {
        User user = userService.findById(id);
        if (user != null) {
            return ResponseEntity.ok(user);
        } else {
            return ResponseEntity.notFound().build();
        }
    }
    
    @PostMapping
    public ResponseEntity<User> createUser(@RequestBody User user) {
        User savedUser = userService.saveUser(user);
        return ResponseEntity.status(HttpStatus.CREATED).body(savedUser);
    }
    
    @PutMapping("/{id}")
    public ResponseEntity<User> updateUser(@PathVariable Long id, @RequestBody User user) {
        User existingUser = userService.findById(id);
        if (existingUser != null) {
            user.setId(id);
            User updatedUser = userService.saveUser(user);
            return ResponseEntity.ok(updatedUser);
        } else {
            return ResponseEntity.notFound().build();
        }
    }
    
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> deleteUser(@PathVariable Long id) {
        User user = userService.findById(id);
        if (user != null) {
            userService.deleteUser(id);
            return ResponseEntity.noContent().build();
        } else {
            return ResponseEntity.notFound().build();
        }
    }
}
```

## 请求映射和参数绑定

### 请求映射注解

- `@RequestMapping`：基本请求映射注解，可用于类和方法
- `@GetMapping`：处理GET请求
- `@PostMapping`：处理POST请求
- `@PutMapping`：处理PUT请求
- `@DeleteMapping`：处理DELETE请求
- `@PatchMapping`：处理PATCH请求

### URL路径变量

```java
@GetMapping("/users/{id}")
public String getUser(@PathVariable("id") Long id, Model model) {
    // 处理请求
    return "user/view";
}

// 多个路径变量
@GetMapping("/orders/{orderId}/items/{itemId}")
public String getItem(@PathVariable Long orderId, @PathVariable Long itemId) {
    // 处理请求
    return "item/view";
}

// 路径变量正则表达式约束
@GetMapping("/users/{id:\d+}")
public String getUserWithNumericId(@PathVariable Long id) {
    // 只接受数字ID
    return "user/view";
}
```

### 请求参数绑定

```java
@GetMapping("/users/search")
public String searchUsers(
        @RequestParam("name") String name,
        @RequestParam("age") int age,
        Model model) {
    // 处理搜索
    return "user/list";
}

// 可选参数
@GetMapping("/users/search")
public String searchUsers(
        @RequestParam(value = "name", required = false) String name,
        @RequestParam(value = "age", required = false) Integer age,
        Model model) {
    // 处理搜索，name和age都是可选的
    return "user/list";
}

// 默认值
@GetMapping("/users")
public String listUsers(
        @RequestParam(value = "page", defaultValue = "1") int page,
        @RequestParam(value = "size", defaultValue = "10") int size,
        Model model) {
    // 分页查询
    return "user/list";
}
```

### 表单数据绑定

```java
@PostMapping("/users/save")
public String saveUser(@ModelAttribute User user) {
    // 保存用户
    return "redirect:/users";
}

// 自定义属性名
@PostMapping("/users/save")
public String saveUser(@ModelAttribute("userForm") User user) {
    // 保存用户
    return "redirect:/users";
}
```

### JSON数据绑定

```java
@PostMapping("/api/users")
public ResponseEntity<User> createUser(@RequestBody User user) {
    // 创建用户
    return ResponseEntity.status(HttpStatus.CREATED).body(savedUser);
}
```

### 模型（Model）和视图（View）

```java
@GetMapping("/users/list")
public String listUsers(Model model) {
    // 添加属性到模型
    model.addAttribute("users", userService.findAllUsers());
    model.addAttribute("message", "用户列表");
    return "user/list"; // 返回视图名称
}

// 使用ModelAndView
@GetMapping("/users/list")
public ModelAndView listUsers() {
    ModelAndView mav = new ModelAndView();
    mav.addObject("users", userService.findAllUsers());
    mav.setViewName("user/list");
    return mav;
}
```

## 视图解析器

### JSP视图解析器

```xml
<bean class="org.springframework.web.servlet.view.InternalResourceViewResolver">
    <property name="prefix" value="/WEB-INF/views/" />
    <property name="suffix" value=".jsp" />
    <property name="viewClass" value="org.springframework.web.servlet.view.JstlView" />
</bean>
```

Java配置：

```java
@Bean
public ViewResolver jspViewResolver() {
    InternalResourceViewResolver resolver = new InternalResourceViewResolver();
    resolver.setPrefix("/WEB-INF/views/");
    resolver.setSuffix(".jsp");
    resolver.setViewClass(JstlView.class);
    resolver.setOrder(2); // 设置优先级
    return resolver;
}
```

### Thymeleaf视图解析器

添加依赖：

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-thymeleaf</artifactId>
</dependency>
```

XML配置：

```xml
<bean id="templateResolver" class="org.thymeleaf.templateresolver.ServletContextTemplateResolver">
    <property name="prefix" value="/WEB-INF/templates/" />
    <property name="suffix" value=".html" />
    <property name="templateMode" value="HTML5" />
    <property name="cacheable" value="false" />
</bean>

<bean id="templateEngine" class="org.thymeleaf.spring5.SpringTemplateEngine">
    <property name="templateResolver" ref="templateResolver" />
</bean>

<bean class="org.thymeleaf.spring5.view.ThymeleafViewResolver">
    <property name="templateEngine" ref="templateEngine" />
    <property name="order" value="1" />
</bean>
```

Java配置：

```java
@Bean
public SpringResourceTemplateResolver templateResolver() {
    SpringResourceTemplateResolver templateResolver = new SpringResourceTemplateResolver();
    templateResolver.setApplicationContext(applicationContext);
    templateResolver.setPrefix("/WEB-INF/templates/");
    templateResolver.setSuffix(".html");
    templateResolver.setTemplateMode(TemplateMode.HTML);
    templateResolver.setCacheable(false);
    return templateResolver;
}

@Bean
public SpringTemplateEngine templateEngine() {
    SpringTemplateEngine templateEngine = new SpringTemplateEngine();
    templateEngine.setTemplateResolver(templateResolver());
    templateEngine.setEnableSpringELCompiler(true);
    return templateEngine;
}

@Bean
public ThymeleafViewResolver viewResolver() {
    ThymeleafViewResolver viewResolver = new ThymeleafViewResolver();
    viewResolver.setTemplateEngine(templateEngine());
    viewResolver.setOrder(1);
    return viewResolver;
}
```

### FreeMarker视图解析器

添加依赖：

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-freemarker</artifactId>
</dependency>
```

XML配置：

```xml
<bean class="org.springframework.web.servlet.view.freemarker.FreeMarkerConfigurer">
    <property name="templateLoaderPath" value="/WEB-INF/templates/" />
    <property name="defaultEncoding" value="UTF-8" />
</bean>

<bean class="org.springframework.web.servlet.view.freemarker.FreeMarkerViewResolver">
    <property name="cache" value="false" />
    <property name="prefix" value="" />
    <property name="suffix" value=".ftl" />
    <property name="contentType" value="text/html;charset=UTF-8" />
</bean>
```

Java配置：

```java
@Bean
public FreeMarkerConfigurer freeMarkerConfigurer() {
    FreeMarkerConfigurer configurer = new FreeMarkerConfigurer();
    configurer.setTemplateLoaderPath("/WEB-INF/templates/");
    configurer.setDefaultEncoding("UTF-8");
    return configurer;
}

@Bean
public FreeMarkerViewResolver freeMarkerViewResolver() {
    FreeMarkerViewResolver resolver = new FreeMarkerViewResolver();
    resolver.setCache(false);
    resolver.setPrefix("");
    resolver.setSuffix(".ftl");
    resolver.setContentType("text/html;charset=UTF-8");
    return resolver;
}
```

## 拦截器

### 创建自定义拦截器

```java
public class LoggingInterceptor implements HandlerInterceptor {

    private static final Logger logger = LoggerFactory.getLogger(LoggingInterceptor.class);
    
    @Override
    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) {
        logger.info("Pre Handle method - Before processing the request");
        logger.info("Request URL: {}", request.getRequestURL());
        return true; // 继续处理请求
    }
    
    @Override
    public void postHandle(HttpServletRequest request, HttpServletResponse response, Object handler, 
                          ModelAndView modelAndView) {
        logger.info("Post Handle method - After processing the request but before rendering the view");
        if (modelAndView != null) {
            logger.info("View name: {}", modelAndView.getViewName());
        }
    }
    
    @Override
    public void afterCompletion(HttpServletRequest request, HttpServletResponse response, Object handler, 
                              Exception ex) {
        logger.info("After Completion method - After rendering the view");
        if (ex != null) {
            logger.error("Exception occurred: {}", ex.getMessage());
        }
    }
}

// 登录验证拦截器
public class LoginInterceptor implements HandlerInterceptor {
    
    @Override
    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) throws Exception {
        // 检查用户是否已登录
        HttpSession session = request.getSession();
        User user = (User) session.getAttribute("user");
        
        if (user == null) {
            // 用户未登录，重定向到登录页面
            response.sendRedirect(request.getContextPath() + "/login");
            return false;
        }
        
        return true;
    }
}
```

### 配置拦截器

XML配置：

```xml
<mvc:interceptors>
    <!-- 全局拦截器 -->
    <bean class="com.example.interceptor.LoggingInterceptor" />
    
    <!-- 特定路径拦截器 -->
    <mvc:interceptor>
        <mvc:mapping path="/admin/**" />
        <mvc:exclude-mapping path="/admin/login" />
        <mvc:exclude-mapping path="/admin/css/**" />
        <mvc:exclude-mapping path="/admin/js/**" />
        <bean class="com.example.interceptor.LoginInterceptor" />
    </mvc:interceptor>
</mvc:interceptors>
```

Java配置：

```java
@Configuration
@EnableWebMvc
public class WebConfig implements WebMvcConfigurer {
    
    @Override
    public void addInterceptors(InterceptorRegistry registry) {
        // 全局拦截器
        registry.addInterceptor(new LoggingInterceptor());
        
        // 特定路径拦截器
        registry.addInterceptor(new LoginInterceptor())
                .addPathPatterns("/admin/**")
                .excludePathPatterns("/admin/login")
                .excludePathPatterns("/admin/css/**")
                .excludePathPatterns("/admin/js/**");
    }
}
```

## 文件上传

### 配置文件上传

XML配置：

```xml
<bean id="multipartResolver" class="org.springframework.web.multipart.commons.CommonsMultipartResolver">
    <property name="maxUploadSize" value="5242880" /> <!-- 5MB -->
    <property name="maxUploadSizePerFile" value="1048576" /> <!-- 1MB -->
    <property name="defaultEncoding" value="UTF-8" />
</bean>
```

Java配置：

```java
@Bean
public CommonsMultipartResolver multipartResolver() {
    CommonsMultipartResolver resolver = new CommonsMultipartResolver();
    resolver.setMaxUploadSize(5242880); // 5MB
    resolver.setMaxUploadSizePerFile(1048576); // 1MB
    resolver.setDefaultEncoding("UTF-8");
    return resolver;
}
```

Spring Boot配置：

```properties
# 在application.properties中配置
spring.servlet.multipart.max-file-size=1MB
spring.servlet.multipart.max-request-size=5MB
spring.servlet.multipart.enabled=true
```

### 文件上传控制器

```java
@Controller
public class FileUploadController {
    
    @GetMapping("/upload")
    public String uploadForm() {
        return "uploadForm";
    }
    
    @PostMapping("/upload")
    public String handleFileUpload(@RequestParam("file") MultipartFile file, Model model) {
        // 检查文件是否为空
        if (file.isEmpty()) {
            model.addAttribute("message", "请选择要上传的文件");
            return "uploadForm";
        }
        
        try {
            // 获取文件内容和信息
            String fileName = StringUtils.cleanPath(file.getOriginalFilename());
            String contentType = file.getContentType();
            byte[] bytes = file.getBytes();
            
            // 保存文件到服务器
            Path path = Paths.get("uploads/" + fileName);
            Files.createDirectories(path.getParent());
            Files.write(path, bytes);
            
            model.addAttribute("message", "文件上传成功: " + fileName);
        } catch (IOException ex) {
            model.addAttribute("message", "文件上传失败: " + ex.getMessage());
        }
        
        return "uploadForm";
    }
    
    // 多文件上传
    @PostMapping("/uploadMultiple")
    public String handleMultipleFileUpload(@RequestParam("files") List<MultipartFile> files, Model model) {
        StringBuilder message = new StringBuilder();
        
        for (MultipartFile file : files) {
            if (file.isEmpty()) {
                message.append("请选择要上传的文件<br/>");
                continue;
            }
            
            try {
                String fileName = StringUtils.cleanPath(file.getOriginalFilename());
                byte[] bytes = file.getBytes();
                
                // 保存文件
                Path path = Paths.get("uploads/" + fileName);
                Files.createDirectories(path.getParent());
                Files.write(path, bytes);
                
                message.append("文件上传成功: " + fileName + "<br/>");
            } catch (IOException ex) {
                message.append("文件上传失败: " + ex.getMessage() + "<br/>");
            }
        }
        
        model.addAttribute("message", message.toString());
        return "uploadForm";
    }
}
```

### 上传表单（JSP）

```jsp
<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<html>
<head>
    <title>文件上传</title>
</head>
<body>
    <h2>文件上传</h2>
    
    <!-- 单文件上传 -->
    <form method="post" action="/upload" enctype="multipart/form-data">
        <input type="file" name="file" /><br/><br/>
        <button type="submit">上传</button>
    </form>
    
    <hr/>
    
    <!-- 多文件上传 -->
    <form method="post" action="/uploadMultiple" enctype="multipart/form-data">
        <input type="file" name="files" multiple /><br/><br/>
        <button type="submit">批量上传</button>
    </form>
    
    <c:if test="${not empty message}">
        <div>${message}</div>
    </c:if>
</body>
</html>
```

## 国际化

### 配置国际化

XML配置：

```xml
<!-- 配置消息源 -->
<bean id="messageSource" class="org.springframework.context.support.ReloadableResourceBundleMessageSource">
    <property name="basename" value="classpath:i18n/messages" />
    <property name="defaultEncoding" value="UTF-8" />
    <property name="cacheSeconds" value="3600" />
</bean>

<!-- 配置地区解析器 -->
<bean id="localeResolver" class="org.springframework.web.servlet.i18n.SessionLocaleResolver">
    <property name="defaultLocale" value="zh_CN" />
</bean>

<!-- 配置地区拦截器 -->
<mvc:interceptors>
    <bean class="org.springframework.web.servlet.i18n.LocaleChangeInterceptor">
        <property name="paramName" value="lang" />
    </bean>
</mvc:interceptors>
```

Java配置：

```java
@Configuration
public class I18nConfig {
    
    @Bean
    public MessageSource messageSource() {
        ReloadableResourceBundleMessageSource messageSource = new ReloadableResourceBundleMessageSource();
        messageSource.setBasename("classpath:i18n/messages");
        messageSource.setDefaultEncoding("UTF-8");
        messageSource.setCacheSeconds(3600);
        return messageSource;
    }
    
    @Bean
    public LocaleResolver localeResolver() {
        SessionLocaleResolver resolver = new SessionLocaleResolver();
        resolver.setDefaultLocale(Locale.SIMPLIFIED_CHINESE);
        return resolver;
    }
    
    @Bean
    public LocaleChangeInterceptor localeChangeInterceptor() {
        LocaleChangeInterceptor interceptor = new LocaleChangeInterceptor();
        interceptor.setParamName("lang");
        return interceptor;
    }
}

// 在WebConfig中注册拦截器
@Configuration
@EnableWebMvc
public class WebConfig implements WebMvcConfigurer {
    
    @Autowired
    private LocaleChangeInterceptor localeChangeInterceptor;
    
    @Override
    public void addInterceptors(InterceptorRegistry registry) {
        registry.addInterceptor(localeChangeInterceptor);
    }
}
```

### 创建国际化资源文件

创建以下资源文件：
- `src/main/resources/i18n/messages.properties` (默认)
- `src/main/resources/i18n/messages_zh_CN.properties` (中文)
- `src/main/resources/i18n/messages_en_US.properties` (英文)

**messages.properties**：
```
welcome.message=Welcome to our application
user.name=User Name
user.email=Email Address
submit.button=Submit
reset.button=Reset
```

**messages_zh_CN.properties**：
```
welcome.message=欢迎使用我们的应用
user.name=用户名
user.email=电子邮箱
submit.button=提交
reset.button=重置
```

**messages_en_US.properties**：
```
welcome.message=Welcome to our application
user.name=User Name
user.email=Email Address
submit.button=Submit
reset.button=Reset
```

### 在控制器中使用国际化

```java
@Controller
public class HomeController {
    
    @Autowired
    private MessageSource messageSource;
    
    @GetMapping("/")
    public String home(Locale locale, Model model) {
        // 获取国际化消息
        String welcomeMessage = messageSource.getMessage("welcome.message", null, locale);
        model.addAttribute("welcomeMessage", welcomeMessage);
        return "home";
    }
}
```

### 在JSP中使用国际化

```jsp
<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib uri="http://www.springframework.org/tags" prefix="spring" %>
<%@ taglib uri="http://java.sun.com/jsp/jstl/core" prefix="c" %>
<html>
<head>
    <title><spring:message code="welcome.message" /></title>
</head>
<body>
    <!-- 语言切换 -->
    <div>
        <a href="?lang=zh_CN">中文</a> | 
        <a href="?lang=en_US">English</a>
    </div>
    
    <h1><spring:message code="welcome.message" /></h1>
    
    <form>
        <div>
            <label><spring:message code="user.name" />:</label>
            <input type="text" />
        </div>
        <div>
            <label><spring:message code="user.email" />:</label>
            <input type="email" />
        </div>
        <div>
            <button type="submit"><spring:message code="submit.button" /></button>
            <button type="reset"><spring:message code="reset.button" /></button>
        </div>
    </form>
</body>
</html>
```

## 异常处理

### 全局异常处理器

```java
@ControllerAdvice
public class GlobalExceptionHandler {
    
    private static final Logger logger = LoggerFactory.getLogger(GlobalExceptionHandler.class);
    
    // 处理所有异常
    @ExceptionHandler(Exception.class)
    public ModelAndView handleException(Exception ex, HttpServletRequest request) {
        logger.error("请求URL: {}, 发生异常: {}", request.getRequestURL(), ex.getMessage());
        
        ModelAndView mav = new ModelAndView();
        mav.addObject("exception", ex);
        mav.addObject("url", request.getRequestURL());
        mav.setViewName("error/general");
        return mav;
    }
    
    // 处理特定异常
    @ExceptionHandler(ResourceNotFoundException.class)
    public ModelAndView handleResourceNotFound(ResourceNotFoundException ex, HttpServletRequest request) {
        logger.error("资源未找到 - URL: {}, 异常: {}", request.getRequestURL(), ex.getMessage());
        
        ModelAndView mav = new ModelAndView();
        mav.addObject("exception", ex);
        mav.addObject("url", request.getRequestURL());
        mav.setStatus(HttpStatus.NOT_FOUND);
        mav.setViewName("error/404");
        return mav;
    }
    
    // 处理表单验证异常
    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ResponseEntity<?> handleValidationError(MethodArgumentNotValidException ex) {
        List<String> errors = ex.getBindingResult().getFieldErrors().stream()
                .map(fieldError -> fieldError.getField() + ": " + fieldError.getDefaultMessage())
                .collect(Collectors.toList());
        
        ErrorResponse error = new ErrorResponse("Validation Failed", errors);
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }
    
    // REST API异常处理
    @ExceptionHandler(ResourceNotFoundException.class)
    public ResponseEntity<?> handleResourceNotFoundRest(ResourceNotFoundException ex) {
        ErrorResponse error = new ErrorResponse("Resource Not Found", Collections.singletonList(ex.getMessage()));
        return new ResponseEntity<>(error, HttpStatus.NOT_FOUND);
    }
    
    // 内部错误处理
    @ExceptionHandler(InternalServerErrorException.class)
    public ResponseEntity<?> handleInternalError(InternalServerErrorException ex) {
        ErrorResponse error = new ErrorResponse("Internal Server Error", Collections.singletonList(ex.getMessage()));
        return new ResponseEntity<>(error, HttpStatus.INTERNAL_SERVER_ERROR);
    }
    
    // 错误响应类
    public static class ErrorResponse {
        private String message;
        private List<String> errors;
        
        // 构造函数、getter和setter
    }
}
```

### 自定义异常类

```java
// 资源未找到异常
public class ResourceNotFoundException extends RuntimeException {
    
    private static final long serialVersionUID = 1L;
    
    private String resourceName;
    private String fieldName;
    private Object fieldValue;
    
    public ResourceNotFoundException(String resourceName, String fieldName, Object fieldValue) {
        super(String.format("%s not found with %s : '%s'", resourceName, fieldName, fieldValue));
        this.resourceName = resourceName;
        this.fieldName = fieldName;
        this.fieldValue = fieldValue;
    }
    
    // getter方法
}

// 业务异常
public class BusinessException extends RuntimeException {
    
    private static final long serialVersionUID = 1L;
    
    private String errorCode;
    private Object[] args;
    
    public BusinessException(String message) {
        super(message);
    }
    
    public BusinessException(String message, Throwable cause) {
        super(message, cause);
    }
    
    public BusinessException(String errorCode, String message) {
        super(message);
        this.errorCode = errorCode;
    }
    
    // getter方法
}
```

## 数据验证

### 使用JSR-303/JSR-380验证

添加依赖：

```xml
<!-- JSR-303/JSR-380验证API -->
<dependency>
    <groupId>javax.validation</groupId>
    <artifactId>validation-api</artifactId>
    <version>2.0.1.Final</version>
</dependency>

<!-- Hibernate Validator实现 -->
<dependency>
    <groupId>org.hibernate.validator</groupId>
    <artifactId>hibernate-validator</artifactId>
    <version>6.0.16.Final</version>
</dependency>
```

### 在实体类中添加验证注解

```java
public class User {
    
    @NotBlank(message = "用户名不能为空")
    @Size(min = 3, max = 50, message = "用户名长度必须在3到50个字符之间")
    private String username;
    
    @NotBlank(message = "电子邮箱不能为空")
    @Email(message = "请输入有效的电子邮箱地址")
    private String email;
    
    @NotBlank(message = "密码不能为空")
    @Size(min = 6, message = "密码长度至少为6个字符")
    private String password;
    
    @NotNull(message = "年龄不能为空")
    @Min(value = 18, message = "年龄必须大于等于18岁")
    @Max(value = 120, message = "年龄必须小于等于120岁")
    private Integer age;
    
    // getter和setter方法
}
```

### 在控制器中验证数据

```java
@Controller
public class UserController {
    
    @PostMapping("/users/save")
    public String saveUser(
            @Valid @ModelAttribute User user,
            BindingResult bindingResult,
            Model model) {
        
        // 检查验证结果
        if (bindingResult.hasErrors()) {
            // 验证失败，返回表单页面
            return "user/form";
        }
        
        // 验证成功，保存用户
        userService.saveUser(user);
        return "redirect:/users";
    }
    
    // REST API验证
    @PostMapping("/api/users")
    public ResponseEntity<?> createUser(
            @Valid @RequestBody User user,
            BindingResult bindingResult) {
        
        if (bindingResult.hasErrors()) {
            // 收集错误信息
            List<String> errors = bindingResult.getFieldErrors().stream()
                    .map(fieldError -> fieldError.getField() + ": " + fieldError.getDefaultMessage())
                    .collect(Collectors.toList());
            
            return new ResponseEntity<>(errors, HttpStatus.BAD_REQUEST);
        }
        
        User savedUser = userService.saveUser(user);
        return new ResponseEntity<>(savedUser, HttpStatus.CREATED);
    }
}
```

### 在JSP中显示验证错误

```jsp
<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<%@ taglib uri="http://www.springframework.org/tags/form" prefix="form" %>
<html>
<head>
    <title>用户表单</title>
    <style>
        .error { color: red; }
        .field-error { border: 1px solid red; }
    </style>
</head>
<body>
    <h2>用户表单</h2>
    
    <form:form modelAttribute="user" action="/users/save" method="post">
        <div>
            <form:label path="username">用户名</form:label><br/>
            <form:input path="username" cssErrorClass="field-error" />
            <form:errors path="username" cssClass="error" />
        </div>
        
        <div>
            <form:label path="email">电子邮箱</form:label><br/>
            <form:input path="email" cssErrorClass="field-error" />
            <form:errors path="email" cssClass="error" />
        </div>
        
        <div>
            <form:label path="password">密码</form:label><br/>
            <form:password path="password" cssErrorClass="field-error" />
            <form:errors path="password" cssClass="error" />
        </div>
        
        <div>
            <form:label path="age">年龄</form:label><br/>
            <form:input path="age" type="number" cssErrorClass="field-error" />
            <form:errors path="age" cssClass="error" />
        </div>
        
        <div>
            <button type="submit">提交</button>
        </div>
    </form:form>
</body>
</html>
```

## RESTful API开发

### RESTful设计原则

1. **资源命名**：使用名词表示资源，而不是动词
2. **HTTP方法**：使用适当的HTTP方法表示操作
   - GET：获取资源
   - POST：创建资源
   - PUT：更新资源
   - DELETE：删除资源
   - PATCH：部分更新资源
3. **状态码**：使用适当的HTTP状态码表示请求结果
4. **URI结构**：使用层次化的URI结构
5. **无状态**：API设计应该是无状态的

### REST控制器示例

```java
@RestController
@RequestMapping("/api/products")
public class ProductRestController {
    
    @Autowired
    private ProductService productService;
    
    // 获取所有产品
    @GetMapping
    public ResponseEntity<List<Product>> getAllProducts(
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "10") int size) {
        PageRequest pageable = PageRequest.of(page, size);
        Page<Product> productPage = productService.findAll(pageable);
        
        return ResponseEntity.ok(productPage.getContent());
    }
    
    // 获取单个产品
    @GetMapping("/{id}")
    public ResponseEntity<Product> getProductById(@PathVariable Long id) {
        Product product = productService.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("Product", "id", id));
        
        return ResponseEntity.ok(product);
    }
    
    // 创建产品
    @PostMapping
    public ResponseEntity<Product> createProduct(@Valid @RequestBody Product product) {
        Product savedProduct = productService.save(product);
        return ResponseEntity.created(URI.create("/api/products/" + savedProduct.getId()))
                .body(savedProduct);
    }
    
    // 更新产品
    @PutMapping("/{id}")
    public ResponseEntity<Product> updateProduct(
            @PathVariable Long id, 
            @Valid @RequestBody Product product) {
        
        Product existingProduct = productService.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("Product", "id", id));
        
        // 更新字段
        existingProduct.setName(product.getName());
        existingProduct.setPrice(product.getPrice());
        existingProduct.setDescription(product.getDescription());
        
        Product updatedProduct = productService.save(existingProduct);
        return ResponseEntity.ok(updatedProduct);
    }
    
    // 部分更新产品
    @PatchMapping("/{id}")
    public ResponseEntity<Product> patchProduct(
            @PathVariable Long id, 
            @RequestBody Map<String, Object> updates) {
        
        Product product = productService.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("Product", "id", id));
        
        // 应用部分更新
        if (updates.containsKey("name")) {
            product.setName((String) updates.get("name"));
        }
        if (updates.containsKey("price")) {
            product.setPrice((BigDecimal) updates.get("price"));
        }
        
        Product updatedProduct = productService.save(product);
        return ResponseEntity.ok(updatedProduct);
    }
    
    // 删除产品
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> deleteProduct(@PathVariable Long id) {
        Product product = productService.findById(id)
                .orElseThrow(() -> new ResourceNotFoundException("Product", "id", id));
        
        productService.delete(id);
        return ResponseEntity.noContent().build();
    }
    
    // 搜索产品
    @GetMapping("/search")
    public ResponseEntity<List<Product>> searchProducts(
            @RequestParam String keyword) {
        List<Product> products = productService.searchByName(keyword);
        return ResponseEntity.ok(products);
    }
}
```

### 版本控制

```java
// URI版本控制
@RestController
@RequestMapping("/api/v1/products")
public class ProductRestControllerV1 {
    // V1 API实现
}

@RestController
@RequestMapping("/api/v2/products")
public class ProductRestControllerV2 {
    // V2 API实现
}

// 请求参数版本控制
@RestController
@RequestMapping("/api/products")
public class ProductRestController {
    
    @GetMapping(params = "version=1")
    public List<Product> getProductsV1() {
        // V1实现
    }
    
    @GetMapping(params = "version=2")
    public List<ProductV2> getProductsV2() {
        // V2实现
    }
}

// HTTP头版本控制
@RestController
@RequestMapping("/api/products")
public class ProductRestController {
    
    @GetMapping(headers = "X-API-Version=1")
    public List<Product> getProductsV1() {
        // V1实现
    }
    
    @GetMapping(headers = "X-API-Version=2")
    public List<ProductV2> getProductsV2() {
        // V2实现
    }
}
```

## 常见面试问题

1. **Spring MVC的核心组件有哪些？**
   - DispatcherServlet：前端控制器，接收所有请求
   - HandlerMapping：根据URL找到对应的处理器
   - HandlerAdapter：调用处理器处理请求
   - Controller：处理请求的控制器
   - ModelAndView：封装模型数据和视图信息
   - ViewResolver：解析视图名称为具体视图
   - View：渲染模型数据的视图

2. **Spring MVC的工作流程是怎样的？**
   - 用户发送HTTP请求到DispatcherServlet
   - DispatcherServlet调用HandlerMapping找到对应的Controller
   - HandlerMapping返回HandlerExecutionChain（包含Controller和拦截器）
   - DispatcherServlet通过HandlerAdapter调用Controller处理请求
   - Controller处理请求并返回ModelAndView
   - DispatcherServlet调用ViewResolver解析视图
   - ViewResolver返回具体的View对象
   - DispatcherServlet调用View的render方法渲染视图
   - DispatcherServlet返回响应给用户

3. **@Controller和@RestController的区别是什么？**
   - @Controller用于创建处理HTTP请求的控制器，返回视图名称
   - @RestController是@Controller和@ResponseBody的组合，用于创建RESTful API，返回JSON或XML等数据
   - @Controller通常与视图解析器配合使用，@RestController通常用于API开发

4. **@RequestMapping注解的作用是什么？它有哪些属性？**
   - @RequestMapping用于映射HTTP请求到控制器方法
   - 主要属性：value/path（请求URL）、method（HTTP方法）、params（请求参数）、headers（请求头）、consumes（请求内容类型）、produces（响应内容类型）

5. **Spring MVC的视图解析器有哪些？**
   - InternalResourceViewResolver：JSP视图解析器
   - ThymeleafViewResolver：Thymeleaf视图解析器
   - FreeMarkerViewResolver：FreeMarker视图解析器
   - VelocityViewResolver：Velocity视图解析器（已过时）
   - ContentNegotiatingViewResolver：内容协商视图解析器

6. **Spring MVC的拦截器有什么作用？如何实现？**
   - 拦截器用于在请求处理前后进行一些操作，如日志记录、权限验证等
   - 实现HandlerInterceptor接口或继承HandlerInterceptorAdapter类
   - 实现preHandle、postHandle、afterCompletion三个方法
   - 在Spring配置中注册拦截器

7. **Spring MVC如何处理表单提交？**
   - 使用@RequestParam注解获取表单参数
   - 使用@ModelAttribute注解将表单数据绑定到对象
   - 使用@Valid注解和BindingResult进行表单验证
   - 返回视图名称或重定向到其他URL

8. **Spring MVC如何实现文件上传？**
   - 配置MultipartResolver（如CommonsMultipartResolver或StandardServletMultipartResolver）
   - 在表单中设置enctype="multipart/form-data"
   - 在控制器方法中使用@RequestParam("file") MultipartFile参数接收上传的文件
   - 调用MultipartFile的方法获取文件信息并保存

9. **Spring MVC如何实现RESTful API？**
   - 使用@RestController注解创建控制器
   - 使用@GetMapping、@PostMapping、@PutMapping、@DeleteMapping等注解映射HTTP方法
   - 使用@PathVariable注解获取URL路径参数
   - 使用@RequestBody注解接收JSON数据
   - 使用ResponseEntity返回不同的HTTP状态码和响应体

10. **Spring MVC的异常处理机制有哪些？**
    - 使用@ExceptionHandler注解处理特定控制器的异常
    - 使用@ControllerAdvice注解实现全局异常处理
    - 实现HandlerExceptionResolver接口自定义异常解析器
    - 配置SimpleMappingExceptionResolver将异常映射到视图

## 最佳实践

1. **控制器设计**
   - 控制器应该保持简洁，只负责处理请求和响应
   - 业务逻辑应该放在Service层
   - 使用合适的注解（@Controller、@RestController）
   - 遵循RESTful设计原则（如果是API开发）

2. **参数验证**
   - 使用JSR-303/JSR-380注解进行数据验证
   - 在控制器中检查验证结果并提供友好的错误信息
   - 为复杂验证场景实现自定义验证器

3. **异常处理**
   - 实现全局异常处理器（@ControllerAdvice）
   - 创建自定义异常类表示业务异常
   - 为不同类型的异常提供适当的HTTP状态码
   - 记录异常日志但不要向客户端暴露敏感信息

4. **安全性**
   - 使用HTTPS保护敏感数据传输
   - 实现适当的认证和授权机制
   - 防止常见的Web安全漏洞（如XSS、CSRF、SQL注入）
   - 验证用户输入和请求参数

5. **性能优化**
   - 使用缓存减少重复计算和数据库查询
   - 实现懒加载减少初始加载时间
   - 优化数据库查询和连接池配置
   - 适当使用异步处理和并行执行

6. **测试**
   - 编写单元测试测试控制器方法
   - 使用MockMvc测试HTTP请求和响应
   - 编写集成测试验证组件间交互
   - 测试各种异常场景和边界条件

7. **文档**
   - 为API提供清晰的文档
   - 可以使用Swagger自动生成API文档
   - 为复杂逻辑添加适当的注释
   - 维护更新日志和版本信息

## 快速入门提示

1. **使用Spring Initializr快速创建项目**
   - 使用Spring Initializr选择Web依赖快速创建Spring MVC项目
   - 或使用IDE的Spring项目向导

2. **从简单控制器开始**
   - 先创建一个简单的控制器，理解基本的请求映射和视图返回
   - 逐步添加更复杂的功能

3. **学习注解的使用**
   - 熟悉@RequestMapping及其变体（@GetMapping等）
   - 理解@RequestParam、@PathVariable、@RequestBody等参数绑定注解
   - 掌握@Valid和BindingResult进行数据验证

4. **理解视图解析机制**
   - 学习配置不同的视图解析器
   - 尝试使用JSP、Thymeleaf等不同的视图技术

5. **实现常见功能**
   - 实现文件上传功能
   - 添加国际化支持
   - 配置拦截器进行日志记录或权限验证
   - 实现异常处理机制