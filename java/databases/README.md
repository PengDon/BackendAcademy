# Java数据库操作知识点

## 核心概念速查

### 1. JDBC (Java Database Connectivity)
- **特点**：Java访问数据库的标准API
- **优势**：直接操作数据库，性能好，灵活度高
- **核心组件**：
  - DriverManager：管理数据库驱动
  - Connection：数据库连接
  - Statement/PreparedStatement：执行SQL语句
  - ResultSet：查询结果集
  - SQLException：数据库异常
- **快速示例**：
  ```java
  import java.sql.*;
  
  public class JdbcExample {
      public static void main(String[] args) {
          // 数据库连接信息
          String url = "jdbc:mysql://localhost:3306/testdb?useSSL=false&serverTimezone=UTC";
          String username = "root";
          String password = "password";
          
          // 声明连接、语句和结果集
          Connection conn = null;
          PreparedStatement pstmt = null;
          ResultSet rs = null;
          
          try {
              // 加载驱动（JDBC 4.0+不需要显式加载）
              // Class.forName("com.mysql.cj.jdbc.Driver");
              
              // 建立连接
              conn = DriverManager.getConnection(url, username, password);
              System.out.println("数据库连接成功");
              
              // 创建表
              String createTableSQL = "CREATE TABLE IF NOT EXISTS users (" +
                                      "id INT AUTO_INCREMENT PRIMARY KEY, " +
                                      "name VARCHAR(50) NOT NULL, " +
                                      "email VARCHAR(100) NOT NULL UNIQUE)";
              try (Statement stmt = conn.createStatement()) {
                  stmt.executeUpdate(createTableSQL);
                  System.out.println("表创建成功");
              }
              
              // 插入数据（使用PreparedStatement防止SQL注入）
              String insertSQL = "INSERT INTO users (name, email) VALUES (?, ?)";
              pstmt = conn.prepareStatement(insertSQL, Statement.RETURN_GENERATED_KEYS);
              pstmt.setString(1, "张三");
              pstmt.setString(2, "zhangsan@example.com");
              int affectedRows = pstmt.executeUpdate();
              
              // 获取生成的ID
              if (affectedRows > 0) {
                  rs = pstmt.getGeneratedKeys();
                  if (rs.next()) {
                      long id = rs.getLong(1);
                      System.out.println("插入成功，生成的ID为: " + id);
                  }
              }
              
              // 查询数据
              String querySQL = "SELECT id, name, email FROM users";
              try (Statement stmt = conn.createStatement();
                   ResultSet resultSet = stmt.executeQuery(querySQL)) {
                  
                  while (resultSet.next()) {
                      int id = resultSet.getInt("id");
                      String name = resultSet.getString("name");
                      String email = resultSet.getString("email");
                      System.out.printf("ID: %d, 姓名: %s, 邮箱: %s\n", id, name, email);
                  }
              }
              
              // 更新数据
              String updateSQL = "UPDATE users SET name = ? WHERE email = ?";
              try (PreparedStatement updateStmt = conn.prepareStatement(updateSQL)) {
                  updateStmt.setString(1, "张三三");
                  updateStmt.setString(2, "zhangsan@example.com");
                  int updatedRows = updateStmt.executeUpdate();
                  System.out.println("更新行数: " + updatedRows);
              }
              
              // 删除数据
              String deleteSQL = "DELETE FROM users WHERE id = ?";
              try (PreparedStatement deleteStmt = conn.prepareStatement(deleteSQL)) {
                  deleteStmt.setInt(1, 1); // 假设ID为1
                  int deletedRows = deleteStmt.executeUpdate();
                  System.out.println("删除行数: " + deletedRows);
              }
              
          } catch (SQLException e) {
              e.printStackTrace();
          } finally {
              // 关闭资源（逆序关闭）
              try {
                  if (rs != null) rs.close();
                  if (pstmt != null) pstmt.close();
                  if (conn != null) conn.close();
              } catch (SQLException e) {
                  e.printStackTrace();
              }
          }
      }
  }
  ```

### 2. JPA (Java Persistence API)
- **特点**：Java持久化规范，ORM（对象关系映射）框架的标准
- **实现**：Hibernate、EclipseLink、OpenJPA等
- **核心概念**：
  - Entity：实体类，映射到数据库表
  - EntityManager：实体管理器，用于CRUD操作
  - JPQL：Java持久化查询语言
  - Transaction：事务管理
- **快速示例**：
  ```java
  import javax.persistence.*;
  import java.util.List;
  
  // 实体类
  @Entity
  @Table(name = "users")
  public class User {
      @Id
      @GeneratedValue(strategy = GenerationType.IDENTITY)
      private Long id;
      
      @Column(name = "name", nullable = false, length = 50)
      private String name;
      
      @Column(name = "email", nullable = false, unique = true, length = 100)
      private String email;
      
      // getter和setter方法
      public Long getId() { return id; }
      public void setId(Long id) { this.id = id; }
      public String getName() { return name; }
      public void setName(String name) { this.name = name; }
      public String getEmail() { return email; }
      public void setEmail(String email) { this.email = email; }
      
      @Override
      public String toString() {
          return "User{" +
                 "id=" + id +
                 ", name='" + name + '\'' +
                 ", email='" + email + '\'' +
                 '}';
      }
  }
  
  // JPA操作示例
  public class JpaExample {
      public static void main(String[] args) {
          // 创建EntityManagerFactory
          EntityManagerFactory emf = Persistence.createEntityManagerFactory("persistence-unit-name");
          EntityManager em = emf.createEntityManager();
          
          try {
              // 开始事务
              em.getTransaction().begin();
              
              // 创建新用户
              User user = new User();
              user.setName("李四");
              user.setEmail("lisi@example.com");
              
              // 保存用户
              em.persist(user);
              System.out.println("保存用户成功，ID: " + user.getId());
              
              // 提交事务
              em.getTransaction().commit();
              
              // 查找用户
              User foundUser = em.find(User.class, user.getId());
              System.out.println("查找结果: " + foundUser);
              
              // 更新用户（需要在事务中）
              em.getTransaction().begin();
              foundUser.setName("李四四");
              em.merge(foundUser); // 或者直接修改，事务提交时会自动保存
              em.getTransaction().commit();
              
              // JPQL查询
              TypedQuery<User> query = em.createQuery("SELECT u FROM User u WHERE u.name LIKE :name", User.class);
              query.setParameter("name", "%李%");
              List<User> users = query.getResultList();
              System.out.println("查询结果数量: " + users.size());
              for (User u : users) {
                  System.out.println(u);
              }
              
              // 删除用户
              em.getTransaction().begin();
              User deleteUser = em.find(User.class, user.getId());
              if (deleteUser != null) {
                  em.remove(deleteUser);
                  System.out.println("删除用户成功");
              }
              em.getTransaction().commit();
              
          } catch (Exception e) {
              if (em.getTransaction().isActive()) {
                  em.getTransaction().rollback();
              }
              e.printStackTrace();
          } finally {
              // 关闭资源
              em.close();
              emf.close();
          }
      }
  }
  ```

### 3. MyBatis
- **特点**：半ORM框架，SQL映射，灵活性高
- **优势**：SQL与代码分离，支持动态SQL，易于优化
- **核心组件**：
  - SqlSessionFactory：SqlSession工厂
  - SqlSession：会话，用于执行SQL
  - Mapper接口：映射SQL语句
  - XML配置文件：定义SQL映射
- **快速示例**：
  ```java
  // 实体类
  public class User {
      private Long id;
      private String name;
      private String email;
      
      // getter和setter方法
      public Long getId() { return id; }
      public void setId(Long id) { this.id = id; }
      public String getName() { return name; }
      public void setName(String name) { this.name = name; }
      public String getEmail() { return email; }
      public void setEmail(String email) { this.email = email; }
      
      @Override
      public String toString() {
          return "User{" +
                 "id=" + id +
                 ", name='" + name + '\'' +
                 ", email='" + email + '\'' +
                 '}';
      }
  }
  
  // Mapper接口
  public interface UserMapper {
      // 添加用户
      int insert(User user);
      
      // 根据ID查找用户
      User selectById(Long id);
      
      // 查找所有用户
      List<User> selectAll();
      
      // 更新用户
      int update(User user);
      
      // 删除用户
      int delete(Long id);
      
      // 根据名称模糊查询
      List<User> selectByNameLike(String name);
  }
  
  // MyBatis配置文件 (mybatis-config.xml)
  /*
  <?xml version="1.0" encoding="UTF-8" ?>
  <!DOCTYPE configuration
          PUBLIC "-//mybatis.org//DTD Config 3.0//EN"
          "http://mybatis.org/dtd/mybatis-3-config.dtd">
  <configuration>
      <environments default="development">
          <environment id="development">
              <transactionManager type="JDBC"/>
              <dataSource type="POOLED">
                  <property name="driver" value="com.mysql.cj.jdbc.Driver"/>
                  <property name="url" value="jdbc:mysql://localhost:3306/testdb?useSSL=false&serverTimezone=UTC"/>
                  <property name="username" value="root"/>
                  <property name="password" value="password"/>
              </dataSource>
          </environment>
      </environments>
      <mappers>
          <mapper resource="mappers/UserMapper.xml"/>
      </mappers>
  </configuration>
  */
  
  // Mapper XML文件 (mappers/UserMapper.xml)
  /*
  <?xml version="1.0" encoding="UTF-8" ?>
  <!DOCTYPE mapper
          PUBLIC "-//mybatis.org//DTD Mapper 3.0//EN"
          "http://mybatis.org/dtd/mybatis-3-mapper.dtd">
  <mapper namespace="com.example.UserMapper">
      <!-- 插入用户 -->
      <insert id="insert" parameterType="com.example.User" useGeneratedKeys="true" keyProperty="id">
          INSERT INTO users (name, email)
          VALUES (#{name}, #{email})
      </insert>
      
      <!-- 根据ID查询用户 -->
      <select id="selectById" resultType="com.example.User">
          SELECT id, name, email
          FROM users
          WHERE id = #{id}
      </select>
      
      <!-- 查询所有用户 -->
      <select id="selectAll" resultType="com.example.User">
          SELECT id, name, email
          FROM users
      </select>
      
      <!-- 更新用户 -->
      <update id="update" parameterType="com.example.User">
          UPDATE users
          SET name = #{name}, email = #{email}
          WHERE id = #{id}
      </update>
      
      <!-- 删除用户 -->
      <delete id="delete" parameterType="java.lang.Long">
          DELETE FROM users
          WHERE id = #{id}
      </delete>
      
      <!-- 根据名称模糊查询 -->
      <select id="selectByNameLike" resultType="com.example.User">
          SELECT id, name, email
          FROM users
          WHERE name LIKE CONCAT('%', #{name}, '%')
      </select>
  </mapper>
  */
  
  // MyBatis使用示例
  public class MyBatisExample {
      public static void main(String[] args) {
          SqlSessionFactory sqlSessionFactory = null;
          SqlSession sqlSession = null;
          
          try {
              // 读取配置文件
              InputStream inputStream = Resources.getResourceAsStream("mybatis-config.xml");
              // 创建SqlSessionFactory
              sqlSessionFactory = new SqlSessionFactoryBuilder().build(inputStream);
              // 获取SqlSession
              sqlSession = sqlSessionFactory.openSession();
              
              // 获取Mapper接口
              UserMapper userMapper = sqlSession.getMapper(UserMapper.class);
              
              // 创建用户
              User user = new User();
              user.setName("王五");
              user.setEmail("wangwu@example.com");
              
              // 插入用户
              int result = userMapper.insert(user);
              System.out.println("插入结果: " + result);
              System.out.println("生成的ID: " + user.getId());
              
              // 提交事务
              sqlSession.commit();
              
              // 查询用户
              User foundUser = userMapper.selectById(user.getId());
              System.out.println("查询结果: " + foundUser);
              
              // 更新用户
              foundUser.setName("王五三");
              int updateResult = userMapper.update(foundUser);
              System.out.println("更新结果: " + updateResult);
              sqlSession.commit();
              
              // 模糊查询
              List<User> users = userMapper.selectByNameLike("王");
              System.out.println("模糊查询结果数量: " + users.size());
              for (User u : users) {
                  System.out.println(u);
              }
              
              // 删除用户
              int deleteResult = userMapper.delete(user.getId());
              System.out.println("删除结果: " + deleteResult);
              sqlSession.commit();
              
          } catch (IOException e) {
              e.printStackTrace();
              if (sqlSession != null) {
                  sqlSession.rollback();
              }
          } finally {
              // 关闭资源
              if (sqlSession != null) {
                  sqlSession.close();
              }
          }
      }
  }
  ```

### 4. Spring Data JPA
- **特点**：Spring对JPA的进一步封装，简化数据访问层开发
- **优势**：自动生成SQL，支持方法名查询，与Spring无缝集成
- **核心概念**：
  - JpaRepository：基础仓库接口
  - CrudRepository：CRUD操作接口
  - PagingAndSortingRepository：分页和排序接口
  - Query注解：自定义查询
- **快速示例**：
  ```java
  // 实体类（与JPA相同）
  @Entity
  @Table(name = "users")
  public class User {
      @Id
      @GeneratedValue(strategy = GenerationType.IDENTITY)
      private Long id;
      
      private String name;
      private String email;
      
      // getter和setter方法...
  }
  
  // Repository接口
  public interface UserRepository extends JpaRepository<User, Long> {
      // 方法名查询（自动生成SQL）
      List<User> findByNameLike(String name);
      User findByEmail(String email);
      List<User> findByName(String name);
      boolean existsByEmail(String email);
      
      // 自定义查询
      @Query("SELECT u FROM User u WHERE u.name = :name")
      List<User> findUsersByName(@Param("name") String name);
      
      // 原生SQL查询
      @Query(value = "SELECT * FROM users WHERE email = :email", nativeQuery = true)
      User findUserByEmailNative(@Param("email") String email);
  }
  
  // Spring Boot Service示例
  @Service
  public class UserService {
      private final UserRepository userRepository;
      
      @Autowired
      public UserService(UserRepository userRepository) {
          this.userRepository = userRepository;
      }
      
      // 创建用户
      public User createUser(User user) {
          return userRepository.save(user);
      }
      
      // 获取所有用户
      public List<User> getAllUsers() {
          return userRepository.findAll();
      }
      
      // 根据ID获取用户
      public Optional<User> getUserById(Long id) {
          return userRepository.findById(id);
      }
      
      // 更新用户
      public User updateUser(Long id, User userDetails) {
          User user = userRepository.findById(id)
                  .orElseThrow(() -> new RuntimeException("用户不存在"));
          
          user.setName(userDetails.getName());
          user.setEmail(userDetails.getEmail());
          
          return userRepository.save(user);
      }
      
      // 删除用户
      public void deleteUser(Long id) {
          userRepository.deleteById(id);
      }
      
      // 分页查询
      public Page<User> findUsersWithPagination(int page, int size) {
          Pageable pageable = PageRequest.of(page, size);
          return userRepository.findAll(pageable);
      }
  }
  
  // Spring Boot Controller示例
  @RestController
  @RequestMapping("/api/users")
  public class UserController {
      private final UserService userService;
      
      @Autowired
      public UserController(UserService userService) {
          this.userService = userService;
      }
      
      // 创建用户
      @PostMapping
      public ResponseEntity<User> createUser(@RequestBody User user) {
          User savedUser = userService.createUser(user);
          return new ResponseEntity<>(savedUser, HttpStatus.CREATED);
      }
      
      // 获取所有用户
      @GetMapping
      public ResponseEntity<List<User>> getAllUsers() {
          List<User> users = userService.getAllUsers();
          return new ResponseEntity<>(users, HttpStatus.OK);
      }
      
      // 根据ID获取用户
      @GetMapping("/{id}")
      public ResponseEntity<User> getUserById(@PathVariable Long id) {
          Optional<User> user = userService.getUserById(id);
          return user.map(value -> new ResponseEntity<>(value, HttpStatus.OK))
                  .orElseGet(() -> new ResponseEntity<>(HttpStatus.NOT_FOUND));
      }
      
      // 更新用户
      @PutMapping("/{id}")
      public ResponseEntity<User> updateUser(@PathVariable Long id, @RequestBody User user) {
          User updatedUser = userService.updateUser(id, user);
          return new ResponseEntity<>(updatedUser, HttpStatus.OK);
      }
      
      // 删除用户
      @DeleteMapping("/{id}")
      public ResponseEntity<Void> deleteUser(@PathVariable Long id) {
          userService.deleteUser(id);
          return new ResponseEntity<>(HttpStatus.NO_CONTENT);
      }
  }
  ```

### 5. NoSQL数据库

#### MongoDB
- **特点**：面向文档的NoSQL数据库，灵活的JSON格式存储
- **Java驱动**：MongoDB Java Driver, Spring Data MongoDB
- **快速示例**：
  ```java
  // 使用MongoDB Java Driver
  import com.mongodb.client.*;
  import org.bson.Document;
  import static com.mongodb.client.model.Filters.*;
  
  public class MongoDBExample {
      public static void main(String[] args) {
          // 连接MongoDB
          try (MongoClient mongoClient = MongoClients.create("mongodb://localhost:27017")) {
              // 访问数据库
              MongoDatabase database = mongoClient.getDatabase("testdb");
              
              // 访问集合
              MongoCollection<Document> collection = database.getCollection("users");
              
              // 创建文档
              Document user = new Document("name", "赵六")
                      .append("email", "zhaoliu@example.com")
                      .append("age", 28)
                      .append("address", new Document("city", "北京").append("district", "朝阳区"));
              
              // 插入文档
              collection.insertOne(user);
              System.out.println("插入成功，ID: " + user.getObjectId("_id"));
              
              // 查询单个文档
              Document foundDocument = collection.find(eq("name", "赵六")).first();
              System.out.println("查询结果: " + foundDocument.toJson());
              
              // 查询多个文档
              MongoCursor<Document> cursor = collection.find().iterator();
              try {
                  while (cursor.hasNext()) {
                      System.out.println(cursor.next().toJson());
                  }
              } finally {
                  cursor.close();
              }
              
              // 更新文档
              collection.updateOne(eq("name", "赵六"), 
                      new Document("$set", new Document("age", 29)));
              System.out.println("更新成功");
              
              // 删除文档
              collection.deleteOne(eq("name", "赵六"));
              System.out.println("删除成功");
              
          } catch (Exception e) {
              e.printStackTrace();
          }
      }
  }
  ```

## 常见面试问题

1. **JDBC中Statement和PreparedStatement的区别？**
   - Statement：执行静态SQL语句，效率较低，有SQL注入风险
   - PreparedStatement：预编译SQL语句，效率高，参数化查询，防止SQL注入
   - 推荐使用PreparedStatement，除非SQL语句完全静态且不包含任何变量

2. **JPA和MyBatis的区别？**
   - JPA：完全ORM，面向对象，SQL自动生成，开发效率高，灵活性相对较低
   - MyBatis：半ORM，SQL映射，SQL可自定义，优化方便，灵活性高，开发工作量相对大
   - 选择依据：简单CRUD用JPA，复杂查询优化用MyBatis

3. **事务的ACID特性是什么？**
   - 原子性(Atomicity)：事务是一个不可分割的工作单位，要么全部执行，要么全部不执行
   - 一致性(Consistency)：事务前后，数据库从一个一致性状态转变为另一个一致性状态
   - 隔离性(Isolation)：多个事务并发执行时，一个事务的执行不应影响其他事务
   - 持久性(Durability)：事务一旦提交，其结果应该永久保存在数据库中

4. **数据库连接池的作用是什么？**
   - 重用数据库连接，减少连接创建和销毁的开销
   - 控制并发连接数，防止数据库过载
   - 提供连接超时、重试等机制，提高系统稳定性
   - 常用连接池：HikariCP, Druid, C3P0, DBCP

5. **什么是SQL注入？如何防止？**
   - SQL注入：攻击者通过在输入中插入恶意SQL代码，来操纵数据库操作
   - 防止方法：
     - 使用PreparedStatement参数化查询
     - 输入验证和过滤
     - 使用ORM框架
     - 最小权限原则配置数据库用户

## 最佳实践

1. **连接管理**：
   - 使用连接池管理数据库连接
   - 确保在finally块中关闭连接、语句和结果集
   - 使用try-with-resources自动关闭资源（Java 7+）

2. **事务管理**：
   - 对需要原子性的操作使用事务
   - 确保事务及时提交或回滚
   - 在Spring中使用@Transactional注解简化事务管理

3. **性能优化**：
   - 使用索引优化查询
   - 只查询需要的字段
   - 批量操作代替单次操作
   - 合理使用缓存

4. **安全实践**：
   - 使用参数化查询防止SQL注入
   - 对敏感数据加密存储
   - 实施最小权限原则
   - 记录SQL操作日志

5. **异常处理**：
   - 捕获并正确处理SQLException
   - 提供有意义的错误消息
   - 记录详细的错误日志
   - 区分不同类型的错误（连接错误、查询错误等）

## 快速入门提示

- 先学习JDBC的基本概念和使用方法
- 然后学习一种ORM框架（如Hibernate/JPA或MyBatis）
- 学习如何使用连接池管理数据库连接
- 掌握事务管理的基本概念和实现方法
- 学习SQL优化的基本技巧
- 尝试结合Spring框架使用数据库操作
- 了解NoSQL数据库的基本概念和使用场景