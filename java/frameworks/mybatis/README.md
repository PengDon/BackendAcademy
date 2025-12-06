# MyBatis框架知识点

## 核心概念

MyBatis是一个优秀的持久层框架，它支持自定义SQL、存储过程以及高级映射。MyBatis避免了几乎所有的JDBC代码和手动设置参数以及获取结果集。MyBatis可以使用简单的XML或注解来配置和映射原生类型、接口和Java的POJO（Plain Old Java Objects）为数据库中的记录。

MyBatis的主要特点包括：

- **灵活的SQL编写**：可以编写原生SQL，更精细地控制SQL执行
- **半自动ORM**：需要手动编写SQL，但提供了自动的对象映射
- **动态SQL**：通过XML标签支持条件查询、循环等动态SQL功能
- **缓存机制**：支持一级缓存和二级缓存
- **多数据源支持**：可以配置多个数据源

## MyBatis架构

MyBatis架构由以下几个主要组件组成：

1. **SqlSessionFactoryBuilder**：用于创建SqlSessionFactory，通常只使用一次
2. **SqlSessionFactory**：创建SqlSession的工厂，通常在应用程序启动时创建并重用
3. **SqlSession**：表示与数据库的一次会话，提供执行SQL、获取Mapper接口等方法
4. **Mapper Interface**：定义SQL操作的接口，MyBatis会自动生成实现类
5. **Mapper XML**：配置SQL语句和结果映射的XML文件

## 基本配置

### mybatis-config.xml配置文件

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<!DOCTYPE configuration
  PUBLIC "-//mybatis.org//DTD Config 3.0//EN"
  "http://mybatis.org/dtd/mybatis-3-config.dtd">
<configuration>
  <!-- 属性配置 -->
  <properties resource="db.properties" />
  
  <!-- 设置 -->
  <settings>
    <!-- 启用延迟加载 -->
    <setting name="lazyLoadingEnabled" value="true" />
    <!-- 启用二级缓存 -->
    <setting name="cacheEnabled" value="true" />
    <!-- 启用驼峰命名转换 -->
    <setting name="mapUnderscoreToCamelCase" value="true" />
    <!-- 日志实现 -->
    <setting name="logImpl" value="STDOUT_LOGGING" />
  </settings>
  
  <!-- 类型别名 -->
  <typeAliases>
    <package name="com.example.entity" />
  </typeAliases>
  
  <!-- 类型处理器 -->
  <typeHandlers>
    <typeHandler handler="com.example.handler.DateTypeHandler" />
  </typeHandlers>
  
  <!-- 环境配置 -->
  <environments default="development">
    <environment id="development">
      <transactionManager type="JDBC" />
      <dataSource type="POOLED">
        <property name="driver" value="${jdbc.driver}" />
        <property name="url" value="${jdbc.url}" />
        <property name="username" value="${jdbc.username}" />
        <property name="password" value="${jdbc.password}" />
      </dataSource>
    </environment>
  </environments>
  
  <!-- 映射器 -->
  <mappers>
    <mapper resource="com/example/mapper/UserMapper.xml" />
    <!-- 或者使用接口扫描 -->
    <package name="com.example.mapper" />
  </mappers>
</configuration>
```

### 数据库属性文件（db.properties）

```properties
# 数据库连接信息
jdbc.driver=com.mysql.jdbc.Driver
jdbc.url=jdbc:mysql://localhost:3306/mybatis_demo
jdbc.username=root
jdbc.password=password

# 连接池配置
jdbc.initialSize=5
jdbc.maxActive=20
jdbc.maxWait=60000
```

### Java配置方式

```java
import org.apache.ibatis.session.SqlSessionFactory;
import org.apache.ibatis.session.SqlSessionFactoryBuilder;
import org.apache.ibatis.io.Resources;
import java.io.InputStream;

public class MyBatisUtil {
    private static SqlSessionFactory sqlSessionFactory;
    
    static {
        try {
            // 加载MyBatis配置文件
            String resource = "mybatis-config.xml";
            InputStream inputStream = Resources.getResourceAsStream(resource);
            // 创建SqlSessionFactory
            sqlSessionFactory = new SqlSessionFactoryBuilder().build(inputStream);
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
    
    public static SqlSessionFactory getSqlSessionFactory() {
        return sqlSessionFactory;
    }
    
    public static SqlSession getSqlSession() {
        // true表示自动提交事务
        return sqlSessionFactory.openSession(true);
    }
    
    public static void closeSqlSession(SqlSession sqlSession) {
        if (sqlSession != null) {
            sqlSession.close();
        }
    }
}
```

## Mapper接口和XML映射文件

### 创建Mapper接口

```java
package com.example.mapper;

import com.example.entity.User;
import java.util.List;
import java.util.Map;

public interface UserMapper {
    // 根据ID查询用户
    User getUserById(Long id);
    
    // 查询所有用户
    List<User> getAllUsers();
    
    // 添加用户
    int addUser(User user);
    
    // 更新用户
    int updateUser(User user);
    
    // 删除用户
    int deleteUser(Long id);
    
    // 根据条件查询用户（使用Map）
    List<User> getUserByCondition(Map<String, Object> map);
    
    // 批量添加用户
    int addUserBatch(List<User> users);
    
    // 批量删除用户
    int deleteUserBatch(Long[] ids);
}
```

### 创建XML映射文件

**UserMapper.xml**

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<!DOCTYPE mapper
  PUBLIC "-//mybatis.org//DTD Mapper 3.0//EN"
  "http://mybatis.org/dtd/mybatis-3-mapper.dtd">

<!-- namespace对应Mapper接口 -->
<mapper namespace="com.example.mapper.UserMapper">
  <!-- 缓存配置 -->
  <cache eviction="LRU" flushInterval="60000" size="512" readOnly="true" />
  
  <!-- 结果映射 -->
  <resultMap id="UserMap" type="User">
    <id column="id" property="id" />
    <result column="username" property="username" />
    <result column="email" property="email" />
    <result column="password" property="password" />
    <result column="created_at" property="createdAt" />
  </resultMap>
  
  <!-- 根据ID查询用户 -->
  <select id="getUserById" parameterType="Long" resultMap="UserMap">
    SELECT * FROM users WHERE id = #{id}
  </select>
  
  <!-- 查询所有用户 -->
  <select id="getAllUsers" resultMap="UserMap">
    SELECT * FROM users
  </select>
  
  <!-- 添加用户 -->
  <insert id="addUser" parameterType="User" useGeneratedKeys="true" keyProperty="id">
    INSERT INTO users (username, email, password, created_at)
    VALUES (#{username}, #{email}, #{password}, #{createdAt})
  </insert>
  
  <!-- 更新用户 -->
  <update id="updateUser" parameterType="User">
    UPDATE users
    SET username = #{username},
        email = #{email},
        password = #{password}
    WHERE id = #{id}
  </update>
  
  <!-- 删除用户 -->
  <delete id="deleteUser" parameterType="Long">
    DELETE FROM users WHERE id = #{id}
  </delete>
  
  <!-- 根据条件查询用户 -->
  <select id="getUserByCondition" parameterType="Map" resultMap="UserMap">
    SELECT * FROM users
    <where>
      <if test="username != null and username != ''">
        AND username LIKE CONCAT('%', #{username}, '%')
      </if>
      <if test="email != null and email != ''">
        AND email = #{email}
      </if>
    </where>
  </select>
  
  <!-- 批量添加用户 -->
  <insert id="addUserBatch" parameterType="java.util.List">
    INSERT INTO users (username, email, password, created_at)
    VALUES
    <foreach collection="list" item="user" separator=",">
      (#{user.username}, #{user.email}, #{user.password}, #{user.createdAt})
    </foreach>
  </insert>
  
  <!-- 批量删除用户 -->
  <delete id="deleteUserBatch" parameterType="Long[]">
    DELETE FROM users
    WHERE id IN
    <foreach collection="array" item="id" open="(" separator="," close=")">
      #{id}
    </foreach>
  </delete>
</mapper>
```

## 基本CRUD操作

### 使用SqlSession执行SQL

```java
public class UserDAO {
    public User getUserById(Long id) {
        SqlSession sqlSession = null;
        try {
            sqlSession = MyBatisUtil.getSqlSession();
            // 方式1：使用命名空间+ID执行SQL
            User user = sqlSession.selectOne("com.example.mapper.UserMapper.getUserById", id);
            return user;
        } finally {
            if (sqlSession != null) {
                sqlSession.close();
            }
        }
    }
    
    public int addUser(User user) {
        SqlSession sqlSession = null;
        try {
            sqlSession = MyBatisUtil.getSqlSession();
            int result = sqlSession.insert("com.example.mapper.UserMapper.addUser", user);
            return result;
        } finally {
            if (sqlSession != null) {
                sqlSession.close();
            }
        }
    }
}
```

### 使用Mapper接口执行SQL

```java
public class UserDAO {
    public User getUserById(Long id) {
        SqlSession sqlSession = null;
        try {
            sqlSession = MyBatisUtil.getSqlSession();
            // 获取Mapper接口的代理对象
            UserMapper userMapper = sqlSession.getMapper(UserMapper.class);
            // 调用接口方法
            User user = userMapper.getUserById(id);
            return user;
        } finally {
            if (sqlSession != null) {
                sqlSession.close();
            }
        }
    }
    
    public List<User> getAllUsers() {
        SqlSession sqlSession = null;
        try {
            sqlSession = MyBatisUtil.getSqlSession();
            UserMapper userMapper = sqlSession.getMapper(UserMapper.class);
            return userMapper.getAllUsers();
        } finally {
            if (sqlSession != null) {
                sqlSession.close();
            }
        }
    }
}
```

## 动态SQL

MyBatis提供了强大的动态SQL功能，可以根据条件动态生成SQL语句。

### if标签

```xml
<select id="getUserByCondition" parameterType="Map" resultMap="UserMap">
  SELECT * FROM users
  WHERE 1=1
  <if test="username != null and username != ''">
    AND username LIKE CONCAT('%', #{username}, '%')
  </if>
  <if test="email != null and email != ''">
    AND email = #{email}
  </if>
  <if test="age != null">
    AND age = #{age}
  </if>
</select>
```

### where标签

```xml
<select id="getUserByCondition" parameterType="Map" resultMap="UserMap">
  SELECT * FROM users
  <where>
    <if test="username != null and username != ''">
      AND username LIKE CONCAT('%', #{username}, '%')
    </if>
    <if test="email != null and email != ''">
      AND email = #{email}
    </if>
  </where>
</select>
```

### choose、when、otherwise标签

```xml
<select id="getUserByCondition" parameterType="Map" resultMap="UserMap">
  SELECT * FROM users
  <where>
    <choose>
      <when test="username != null and username != ''">
        AND username = #{username}
      </when>
      <when test="email != null and email != ''">
        AND email = #{email}
      </when>
      <otherwise>
        AND status = 'ACTIVE'
      </otherwise>
    </choose>
  </where>
</select>
```

### trim标签

```xml
<update id="updateUser" parameterType="User">
  UPDATE users
  <trim prefix="SET" suffixOverrides=",">
    <if test="username != null and username != ''">
      username = #{username},
    </if>
    <if test="email != null and email != ''">
      email = #{email},
    </if>
    <if test="password != null and password != ''">
      password = #{password},
    </if>
  </trim>
  WHERE id = #{id}
</update>
```

### set标签

```xml
<update id="updateUser" parameterType="User">
  UPDATE users
  <set>
    <if test="username != null and username != ''">
      username = #{username},
    </if>
    <if test="email != null and email != ''">
      email = #{email},
    </if>
  </set>
  WHERE id = #{id}
</update>
```

### foreach标签

```xml
<!-- 批量删除 -->
<delete id="deleteUserBatch" parameterType="Long[]">
  DELETE FROM users
  WHERE id IN
  <foreach collection="array" item="id" open="(" separator="," close=")">
    #{id}
  </foreach>
</delete>

<!-- 批量添加 -->
<insert id="addUserBatch" parameterType="java.util.List">
  INSERT INTO users (username, email, password)
  VALUES
  <foreach collection="list" item="user" separator=",">
    (#{user.username}, #{user.email}, #{user.password})
  </foreach>
</insert>

<!-- 动态WHERE条件 -->
<select id="getUserByIds" parameterType="java.util.List" resultMap="UserMap">
  SELECT * FROM users
  WHERE id IN
  <foreach collection="list" item="id" open="(" separator="," close=")">
    #{id}
  </foreach>
</select>
```

## 结果映射

### 基本结果映射

```xml
<resultMap id="UserMap" type="User">
  <!-- 主键映射 -->
  <id column="id" property="id" />
  <!-- 普通字段映射 -->
  <result column="username" property="username" />
  <result column="email" property="email" />
  <result column="password" property="password" />
  <!-- 日期字段映射 -->
  <result column="created_at" property="createdAt" />
  <!-- 自定义类型处理器 -->
  <result column="status" property="status" typeHandler="com.example.handler.StatusTypeHandler" />
</resultMap>

<select id="getUserById" parameterType="Long" resultMap="UserMap">
  SELECT * FROM users WHERE id = #{id}
</select>
```

### 一对一映射

```xml
<!-- 方式1：嵌套查询 -->
<resultMap id="UserWithProfileMap" type="User">
  <id column="id" property="id" />
  <result column="username" property="username" />
  <!-- 一对一关联，使用select查询 -->
  <association property="profile" column="id" select="com.example.mapper.UserProfileMapper.getProfileByUserId" />
</resultMap>

<!-- 方式2：嵌套结果 -->
<resultMap id="UserWithProfileMap" type="User">
  <id column="id" property="id" />
  <result column="username" property="username" />
  <!-- 一对一关联，使用连接查询结果 -->
  <association property="profile" javaType="UserProfile">
    <id column="profile_id" property="id" />
    <result column="nickname" property="nickname" />
    <result column="avatar" property="avatar" />
  </association>
</resultMap>

<select id="getUserWithProfile" parameterType="Long" resultMap="UserWithProfileMap">
  SELECT u.*, p.id as profile_id, p.nickname, p.avatar
  FROM users u
  LEFT JOIN user_profiles p ON u.id = p.user_id
  WHERE u.id = #{id}
</select>
```

### 一对多映射

```xml
<!-- 方式1：嵌套查询 -->
<resultMap id="UserWithOrdersMap" type="User">
  <id column="id" property="id" />
  <result column="username" property="username" />
  <!-- 一对多关联，使用select查询 -->
  <collection property="orders" column="id" ofType="Order" select="com.example.mapper.OrderMapper.getOrdersByUserId" />
</resultMap>

<!-- 方式2：嵌套结果 -->
<resultMap id="UserWithOrdersMap" type="User">
  <id column="id" property="id" />
  <result column="username" property="username" />
  <!-- 一对多关联，使用连接查询结果 -->
  <collection property="orders" ofType="Order">
    <id column="order_id" property="id" />
    <result column="order_no" property="orderNo" />
    <result column="amount" property="amount" />
    <result column="order_time" property="orderTime" />
  </collection>
</resultMap>

<select id="getUserWithOrders" parameterType="Long" resultMap="UserWithOrdersMap">
  SELECT u.*, o.id as order_id, o.order_no, o.amount, o.order_time
  FROM users u
  LEFT JOIN orders o ON u.id = o.user_id
  WHERE u.id = #{id}
</select>
```

### 多对多映射

```xml
<resultMap id="UserWithRolesMap" type="User">
  <id column="id" property="id" />
  <result column="username" property="username" />
  <!-- 多对多关联，通过中间表关联 -->
  <collection property="roles" ofType="Role">
    <id column="role_id" property="id" />
    <result column="role_name" property="roleName" />
    <result column="description" property="description" />
  </collection>
</resultMap>

<select id="getUserWithRoles" parameterType="Long" resultMap="UserWithRolesMap">
  SELECT u.*, r.id as role_id, r.role_name, r.description
  FROM users u
  LEFT JOIN user_roles ur ON u.id = ur.user_id
  LEFT JOIN roles r ON ur.role_id = r.id
  WHERE u.id = #{id}
</select>
```

## 缓存机制

### 一级缓存

MyBatis的一级缓存是SqlSession级别的缓存，默认开启。在同一个SqlSession中，多次执行相同的查询会从缓存中获取结果。

```java
SqlSession sqlSession = MyBatisUtil.getSqlSession();
UserMapper userMapper = sqlSession.getMapper(UserMapper.class);

// 第一次查询，从数据库获取
User user1 = userMapper.getUserById(1L);

// 第二次查询，从一级缓存获取
User user2 = userMapper.getUserById(1L);

// 输出true
System.out.println(user1 == user2);

sqlSession.close();
```

### 二级缓存

MyBatis的二级缓存是Mapper级别的缓存，需要显式配置开启。

#### 开启二级缓存

1. 在MyBatis配置文件中开启二级缓存

```xml
<settings>
  <setting name="cacheEnabled" value="true" />
</settings>
```

2. 在Mapper XML中配置缓存

```xml
<mapper namespace="com.example.mapper.UserMapper">
  <!-- 配置缓存 -->
  <cache
    eviction="LRU"
    flushInterval="60000"
    size="512"
    readOnly="true" />
  
  <!-- 其他SQL配置 -->
</mapper>
```

3. 实体类需要实现Serializable接口

```java
public class User implements Serializable {
    // 实体类定义
}
```

#### 测试二级缓存

```java
// 第一个SqlSession
SqlSession sqlSession1 = MyBatisUtil.getSqlSession();
UserMapper userMapper1 = sqlSession1.getMapper(UserMapper.class);
// 第一次查询，从数据库获取
User user1 = userMapper1.getUserById(1L);
// 关闭SqlSession，将数据写入二级缓存
sqlSession1.close();

// 第二个SqlSession
SqlSession sqlSession2 = MyBatisUtil.getSqlSession();
UserMapper userMapper2 = sqlSession2.getMapper(UserMapper.class);
// 第二次查询，从二级缓存获取
User user2 = userMapper2.getUserById(1L);
sqlSession2.close();

// 输出true，说明两个对象内容相同
System.out.println(user1.equals(user2));
```

### 缓存配置详解

```xml
<cache
  eviction="LRU"            <!-- 缓存回收策略：LRU（最近最少使用）、FIFO（先进先出）、SOFT（软引用）、WEAK（弱引用） -->
  flushInterval="60000"    <!-- 缓存刷新间隔，单位毫秒 -->
  size="512"               <!-- 缓存大小，最多可以存储512个对象 -->
  readOnly="true" />       <!-- 是否只读：true（只读）、false（可读写） -->
```

## 注解配置

MyBatis支持使用注解来配置SQL语句和映射关系。

### 基本注解使用

```java
package com.example.mapper;

import com.example.entity.User;
import org.apache.ibatis.annotations.*;
import java.util.List;

@Mapper
public interface UserMapper {
    // 查询操作
    @Select("SELECT * FROM users WHERE id = #{id}")
    User getUserById(Long id);
    
    // 查询所有
    @Select("SELECT * FROM users")
    List<User> getAllUsers();
    
    // 添加操作
    @Insert("INSERT INTO users (username, email, password) VALUES (#{username}, #{email}, #{password})")
    @Options(useGeneratedKeys = true, keyProperty = "id")
    int addUser(User user);
    
    // 更新操作
    @Update("UPDATE users SET username = #{username}, email = #{email} WHERE id = #{id}")
    int updateUser(User user);
    
    // 删除操作
    @Delete("DELETE FROM users WHERE id = #{id}")
    int deleteUser(Long id);
    
    // 使用@Results定义结果映射
    @Select("SELECT * FROM users WHERE username = #{username}")
    @Results({
        @Result(id = true, column = "id", property = "id"),
        @Result(column = "username", property = "username"),
        @Result(column = "email", property = "email"),
        @Result(column = "created_at", property = "createdAt")
    })
    User getUserByUsername(String username);
    
    // 一对一关联
    @Select("SELECT * FROM users WHERE id = #{id}")
    @Results({
        @Result(id = true, column = "id", property = "id"),
        @Result(column = "username", property = "username"),
        @Result(column = "id", property = "profile", one = @One(select = "com.example.mapper.UserProfileMapper.getProfileByUserId"))
    })
    User getUserWithProfile(Long id);
    
    // 一对多关联
    @Select("SELECT * FROM users WHERE id = #{id}")
    @Results({
        @Result(id = true, column = "id", property = "id"),
        @Result(column = "username", property = "username"),
        @Result(column = "id", property = "orders", many = @Many(select = "com.example.mapper.OrderMapper.getOrdersByUserId"))
    })
    User getUserWithOrders(Long id);
}
```

### 动态SQL注解

MyBatis 3.3+版本支持使用@Provider注解实现动态SQL。

```java
package com.example.mapper;

import com.example.entity.User;
import org.apache.ibatis.annotations.*;
import java.util.List;
import java.util.Map;

@Mapper
public interface UserMapper {
    // 使用@SelectProvider
    @SelectProvider(type = UserSqlProvider.class, method = "getUserByCondition")
    List<User> getUserByCondition(Map<String, Object> condition);
    
    // 使用@InsertProvider
    @InsertProvider(type = UserSqlProvider.class, method = "addUser")
    @Options(useGeneratedKeys = true, keyProperty = "id")
    int addUser(User user);
    
    // 使用@UpdateProvider
    @UpdateProvider(type = UserSqlProvider.class, method = "updateUser")
    int updateUser(User user);
    
    // 使用@DeleteProvider
    @DeleteProvider(type = UserSqlProvider.class, method = "deleteUserBatch")
    int deleteUserBatch(Long[] ids);
}
```

```java
package com.example.provider;

import com.example.entity.User;
import org.apache.ibatis.jdbc.SQL;
import java.util.Map;

public class UserSqlProvider {
    // 动态查询
    public String getUserByCondition(Map<String, Object> condition) {
        return new SQL() {
            {
                SELECT("*");
                FROM("users");
                if (condition.containsKey("username") && condition.get("username") != null) {
                    WHERE("username LIKE CONCAT('%', #{username}, '%')");
                }
                if (condition.containsKey("email") && condition.get("email") != null) {
                    WHERE("email = #{email}");
                }
            }
        }.toString();
    }
    
    // 动态添加
    public String addUser(User user) {
        return new SQL() {
            {
                INSERT_INTO("users");
                if (user.getUsername() != null) {
                    VALUES("username", "#{username}");
                }
                if (user.getEmail() != null) {
                    VALUES("email", "#{email}");
                }
                if (user.getPassword() != null) {
                    VALUES("password", "#{password}");
                }
            }
        }.toString();
    }
    
    // 动态更新
    public String updateUser(User user) {
        return new SQL() {
            {
                UPDATE("users");
                if (user.getUsername() != null) {
                    SET("username = #{username}");
                }
                if (user.getEmail() != null) {
                    SET("email = #{email}");
                }
                WHERE("id = #{id}");
            }
        }.toString();
    }
    
    // 动态删除
    public String deleteUserBatch(Long[] ids) {
        return new SQL() {
            {
                DELETE_FROM("users");
                WHERE("id IN (" + buildIdList(ids) + ")");
            }
        }.toString();
    }
    
    // 构建ID列表字符串
    private String buildIdList(Long[] ids) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < ids.length; i++) {
            sb.append("#{array[").append(i).append("]}");
            if (i < ids.length - 1) {
                sb.append(",");
            }
        }
        return sb.toString();
    }
}
```

## MyBatis与Spring集成

### 使用XML配置

**applicationContext.xml**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<beans xmlns="http://www.springframework.org/schema/beans"
       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
       xmlns:context="http://www.springframework.org/schema/context"
       xsi:schemaLocation="http://www.springframework.org/schema/beans
        http://www.springframework.org/schema/beans/spring-beans.xsd
        http://www.springframework.org/schema/context
        http://www.springframework.org/schema/context/spring-context.xsd">

    <!-- 加载属性文件 -->
    <context:property-placeholder location="classpath:db.properties" />
    
    <!-- 配置数据源 -->
    <bean id="dataSource" class="org.apache.commons.dbcp2.BasicDataSource">
        <property name="driverClassName" value="${jdbc.driver}" />
        <property name="url" value="${jdbc.url}" />
        <property name="username" value="${jdbc.username}" />
        <property name="password" value="${jdbc.password}" />
    </bean>
    
    <!-- 配置SqlSessionFactory -->
    <bean id="sqlSessionFactory" class="org.mybatis.spring.SqlSessionFactoryBean">
        <property name="dataSource" ref="dataSource" />
        <!-- 配置MyBatis配置文件 -->
        <property name="configLocation" value="classpath:mybatis-config.xml" />
        <!-- 配置映射文件 -->
        <property name="mapperLocations" value="classpath*:com/example/mapper/*.xml" />
        <!-- 配置别名包 -->
        <property name="typeAliasesPackage" value="com.example.entity" />
    </bean>
    
    <!-- 配置Mapper接口扫描 -->
    <bean class="org.mybatis.spring.mapper.MapperScannerConfigurer">
        <property name="basePackage" value="com.example.mapper" />
        <property name="sqlSessionFactoryBeanName" value="sqlSessionFactory" />
    </bean>
    
    <!-- 配置事务管理器 -->
    <bean id="transactionManager" class="org.springframework.jdbc.datasource.DataSourceTransactionManager">
        <property name="dataSource" ref="dataSource" />
    </bean>
    
    <!-- 开启注解事务 -->
    <tx:annotation-driven transaction-manager="transactionManager" />
</beans>
```

### 使用Java配置

```java
@Configuration
@EnableTransactionManagement
@MapperScan("com.example.mapper")
public class MyBatisConfig {
    @Autowired
    private Environment environment;
    
    // 配置数据源
    @Bean
    public DataSource dataSource() {
        DriverManagerDataSource dataSource = new DriverManagerDataSource();
        dataSource.setDriverClassName(environment.getRequiredProperty("jdbc.driver"));
        dataSource.setUrl(environment.getRequiredProperty("jdbc.url"));
        dataSource.setUsername(environment.getRequiredProperty("jdbc.username"));
        dataSource.setPassword(environment.getRequiredProperty("jdbc.password"));
        return dataSource;
    }
    
    // 配置SqlSessionFactory
    @Bean
    public SqlSessionFactory sqlSessionFactory(DataSource dataSource) throws Exception {
        SqlSessionFactoryBean factoryBean = new SqlSessionFactoryBean();
        factoryBean.setDataSource(dataSource);
        // 设置类型别名包
        factoryBean.setTypeAliasesPackage("com.example.entity");
        // 设置映射文件路径
        factoryBean.setMapperLocations(new PathMatchingResourcePatternResolver()
            .getResources("classpath*:com/example/mapper/*.xml"));
        // 设置MyBatis配置
        factoryBean.setConfiguration(mybatisConfiguration());
        return factoryBean.getObject();
    }
    
    // 配置MyBatis属性
    @Bean
    public Configuration mybatisConfiguration() {
        Configuration configuration = new Configuration();
        configuration.setMapUnderscoreToCamelCase(true);
        configuration.setCacheEnabled(true);
        return configuration;
    }
    
    // 配置事务管理器
    @Bean
    public DataSourceTransactionManager transactionManager(DataSource dataSource) {
        return new DataSourceTransactionManager(dataSource);
    }
}
```

### 使用Spring Boot集成

**application.properties**

```properties
# 数据库连接信息
spring.datasource.driver-class-name=com.mysql.jdbc.Driver
spring.datasource.url=jdbc:mysql://localhost:3306/mybatis_demo
spring.datasource.username=root
spring.datasource.password=password

# MyBatis配置
mybatis.mapper-locations=classpath:mapper/*.xml
mybatis.type-aliases-package=com.example.entity
mybatis.configuration.map-underscore-to-camel-case=true
mybatis.configuration.cache-enabled=true
```

**主应用类**

```java
@SpringBootApplication
@MapperScan("com.example.mapper")
public class MyBatisDemoApplication {
    public static void main(String[] args) {
        SpringApplication.run(MyBatisDemoApplication.class, args);
    }
}
```

## 常见问题与解决方案

### 参数传递

#### 单个参数

```xml
<!-- 单个参数可以直接使用 -->
<select id="getUserById" parameterType="Long" resultMap="UserMap">
  SELECT * FROM users WHERE id = #{id}
</select>
```

#### 多个参数

```xml
<!-- 使用@Param注解 -->
<select id="getUserByNameAndEmail" resultMap="UserMap">
  SELECT * FROM users WHERE username = #{username} AND email = #{email}
</select>
```

```java
// 在接口中使用@Param注解
User getUserByNameAndEmail(@Param("username") String username, @Param("email") String email);
```

#### 使用Map传递参数

```xml
<!-- 使用Map作为参数 -->
<select id="getUserByCondition" parameterType="Map" resultMap="UserMap">
  SELECT * FROM users WHERE username = #{username} AND email = #{email}
</select>
```

```java
// 使用Map传递参数
Map<String, Object> params = new HashMap<>();
params.put("username", "admin");
params.put("email", "admin@example.com");
List<User> users = userMapper.getUserByCondition(params);
```

#### 使用对象传递参数

```xml
<!-- 使用对象作为参数 -->
<update id="updateUser" parameterType="User">
  UPDATE users SET username = #{username}, email = #{email} WHERE id = #{id}
</update>
```

### 模糊查询

```xml
<!-- 模糊查询 -->
<select id="getUserByUsername" parameterType="String" resultMap="UserMap">
  <!-- MySQL写法 -->
  SELECT * FROM users WHERE username LIKE CONCAT('%', #{username}, '%')
  
  <!-- Oracle写法 -->
  <!-- SELECT * FROM users WHERE username LIKE '%' || #{username} || '%' -->
</select>
```

### 批量操作

```xml
<!-- 批量插入 -->
<insert id="addUserBatch" parameterType="java.util.List">
  INSERT INTO users (username, email, password)
  VALUES
  <foreach collection="list" item="user" separator=",">
    (#{user.username}, #{user.email}, #{user.password})
  </foreach>
</insert>

<!-- 批量更新 -->
<update id="updateUserBatch" parameterType="java.util.List">
  <foreach collection="list" item="user" separator=";">
    UPDATE users
    SET username = #{user.username},
        email = #{user.email}
    WHERE id = #{user.id}
  </foreach>
</update>
```

### 主键返回

```xml
<!-- MySQL主键自增返回 -->
<insert id="addUser" parameterType="User" useGeneratedKeys="true" keyProperty="id">
  INSERT INTO users (username, email, password)
  VALUES (#{username}, #{email}, #{password})
</insert>

<!-- Oracle序列返回 -->
<insert id="addUser" parameterType="User">
  <selectKey keyProperty="id" resultType="Long" order="BEFORE">
    SELECT SEQ_USER.NEXTVAL FROM DUAL
  </selectKey>
  INSERT INTO users (id, username, email, password)
  VALUES (#{id}, #{username}, #{email}, #{password})
</insert>
```

## 常见面试问题

1. **MyBatis是什么？它的主要特点是什么？**
   - MyBatis是一个持久层框架，支持自定义SQL、存储过程和高级映射
   - 主要特点：灵活的SQL编写、半自动ORM、动态SQL、缓存机制

2. **MyBatis和Hibernate的区别是什么？**
   - MyBatis是半自动ORM框架，需要手写SQL；Hibernate是全自动ORM框架，自动生成SQL
   - MyBatis更灵活，适合复杂SQL场景；Hibernate开发效率更高，但SQL优化较困难
   - MyBatis学习曲线较平缓；Hibernate学习曲线较陡峭

3. **MyBatis的一级缓存和二级缓存有什么区别？**
   - 一级缓存是SqlSession级别，默认开启；二级缓存是Mapper级别，需要配置开启
   - 一级缓存作用于同一个SqlSession；二级缓存可在多个SqlSession间共享

4. **MyBatis的动态SQL有哪些标签？**
   - if、where、choose/when/otherwise、trim、set、foreach

5. **MyBatis的#{}和${}有什么区别？**
   - #{}：使用预编译语句，防止SQL注入，推荐使用
   - ${}：直接拼接SQL，有SQL注入风险，适用于表名、列名动态参数

6. **MyBatis的结果映射有哪些方式？**
   - resultType：直接映射到简单类型或POJO
   - resultMap：自定义复杂映射，支持关联查询

7. **MyBatis的关联查询有哪些方式？**
   - 嵌套查询：通过select属性调用其他查询
   - 嵌套结果：通过连接查询一次获取所有数据

8. **MyBatis如何与Spring集成？**
   - 使用SqlSessionFactoryBean创建SqlSessionFactory
   - 使用MapperScannerConfigurer自动扫描Mapper接口
   - 使用@MapperScan注解（Spring Boot）

9. **MyBatis的缓存回收策略有哪些？**
   - LRU：最近最少使用
   - FIFO：先进先出
   - SOFT：软引用
   - WEAK：弱引用

10. **MyBatis如何处理参数？**
    - 单个参数：直接使用
    - 多个参数：使用@Param注解或Map传递
    - 对象参数：通过属性名访问

## 最佳实践

1. **使用Mapper接口方式**
   - 优先使用Mapper接口方式，代码更简洁
   - 接口方法名与XML中SQL语句的id保持一致

2. **合理使用动态SQL**
   - 对于复杂查询，使用动态SQL标签组合条件
   - 使用where、set等标签避免SQL语法错误

3. **优化查询性能**
   - 避免使用SELECT *，只查询需要的字段
   - 合理使用连接查询，避免多次单表查询
   - 对频繁查询使用二级缓存

4. **使用#{}而非${}**
   - 优先使用#{}占位符，防止SQL注入
   - 仅在需要动态表名、列名时使用${}

5. **合理设置事务**
   - 在Service层使用@Transactional注解管理事务
   - 合理设置事务传播行为和隔离级别

6. **使用别名**
   - 为实体类设置别名，简化XML配置
   - 使用驼峰命名转换，简化字段映射

7. **避免N+1查询问题**
   - 对于关联查询，优先使用嵌套结果方式
   - 设置合理的fetchType，避免不必要的关联查询

8. **使用批处理**
   - 对于批量插入、更新操作，使用foreach标签
   - 合理设置批处理大小，避免内存溢出

## 快速入门提示

1. **从基本配置开始**
   - 首先配置数据库连接和基本属性
   - 创建简单的Mapper接口和XML映射文件

2. **掌握基本CRUD操作**
   - 学习如何编写和执行基本的增删改查SQL
   - 理解参数传递和结果映射

3. **学习动态SQL**
   - 掌握各种动态SQL标签的使用
   - 学会编写复杂的条件查询

4. **理解关联查询**
   - 学习一对一、一对多、多对多关联的配置
   - 理解嵌套查询和嵌套结果的区别

5. **集成Spring框架**
   - 学习MyBatis与Spring的集成配置
   - 掌握在Spring Boot中使用MyBatis

6. **优化性能**
   - 学习缓存配置和使用
   - 掌握批处理和预编译SQL

7. **学习注解配置**
   - 了解基本注解的使用
   - 学习使用@Provider实现动态SQL