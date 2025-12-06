# Python数据库操作知识点

## 核心概念速查

### 1. SQLAlchemy
- **特点**：功能强大的ORM框架，支持多种数据库，完整的SQL表达能力
- **优势**：提供SQL表达式语言和ORM功能，事务管理，连接池，跨数据库兼容性
- **核心组件**：
  - Engine：数据库连接和执行引擎
  - Session：会话，管理事务和对象
  - Base/Model：模型基类
  - Column：表列定义
  - Relationship：关系映射
- **快速示例**：
  ```python
  from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Text
  from sqlalchemy.ext.declarative import declarative_base
  from sqlalchemy.orm import sessionmaker, relationship

  # 创建基类
  Base = declarative_base()

  # 定义模型
  class User(Base):
      __tablename__ = 'users'
      
      id = Column(Integer, primary_key=True, autoincrement=True)
      name = Column(String(50), nullable=False)
      email = Column(String(100), unique=True, nullable=False)
      posts = relationship('Post', back_populates='author')
      
      def __repr__(self):
          return f'<User(id={self.id}, name="{self.name}", email="{self.email}")>'

  class Post(Base):
      __tablename__ = 'posts'
      
      id = Column(Integer, primary_key=True, autoincrement=True)
      title = Column(String(200), nullable=False)
      content = Column(Text)
      user_id = Column(Integer, ForeignKey('users.id'))
      author = relationship('User', back_populates='posts')
      
      def __repr__(self):
          return f'<Post(id={self.id}, title="{self.title}")>'

  # 创建引擎
  engine = create_engine('sqlite:///example.db')  # 使用SQLite
  # engine = create_engine('mysql+pymysql://username:password@localhost:3306/testdb')
  # engine = create_engine('postgresql://username:password@localhost:5432/testdb')

  # 创建所有表
  Base.metadata.create_all(engine)

  # 创建会话
  Session = sessionmaker(bind=engine)
  session = Session()

  # 1. 插入数据
  def insert_example():
      # 创建用户
      user1 = User(name='张三', email='zhangsan@example.com')
      user2 = User(name='李四', email='lisi@example.com')
      
      # 添加到会话
      session.add_all([user1, user2])
      
      # 创建帖子
      post1 = Post(title='第一篇文章', content='这是张三的第一篇文章', author=user1)
      post2 = Post(title='第二篇文章', content='这是李四的第一篇文章', author=user2)
      
      # 添加到会话
      session.add_all([post1, post2])
      
      # 提交事务
      session.commit()
      print(f'插入成功: {user1}, {user2}, {post1}, {post2}')

  # 2. 查询数据
  def query_example():
      # 查询所有用户
      all_users = session.query(User).all()
      print("\n所有用户:")
      for user in all_users:
          print(f"{user} - 帖子数: {len(user.posts)}")
      
      # 按条件查询
      user_zhangsan = session.query(User).filter_by(name='张三').first()
      print(f"\n张三的信息: {user_zhangsan}")
      
      # 复杂查询
      posts_by_zhangsan = session.query(Post).join(User).filter(User.name == '张三').all()
      print("\n张三的所有帖子:")
      for post in posts_by_zhangsan:
          print(f"{post}")
      
      # 排序和分页
      sorted_posts = session.query(Post).order_by(Post.id.desc()).limit(2).all()
      print("\n排序后的帖子:")
      for post in sorted_posts:
          print(f"{post}")

  # 3. 更新数据
  def update_example():
      # 查找并更新
      user_to_update = session.query(User).filter_by(name='张三').first()
      if user_to_update:
          user_to_update.email = 'zhangsan_new@example.com'
          session.commit()
          print(f"\n更新后的用户: {user_to_update}")

  # 4. 删除数据
  def delete_example():
      # 删除用户（会级联删除关联的帖子，取决于外键约束设置）
      user_to_delete = session.query(User).filter_by(name='李四').first()
      if user_to_delete:
          session.delete(user_to_delete)
          session.commit()
          print(f"\n删除用户: {user_to_delete.name}")

  # 执行示例
  try:
      print("=== 插入示例 ===")
      insert_example()
      
      print("\n=== 查询示例 ===")
      query_example()
      
      print("\n=== 更新示例 ===")
      update_example()
      
      print("\n=== 删除示例 ===")
      delete_example()
      
      # 再次查询验证
      print("\n=== 最终状态 ===")
      for user in session.query(User).all():
          print(f"{user}")
      
  except Exception as e:
      print(f"发生错误: {e}")
      session.rollback()  # 出错时回滚
  finally:
      session.close()  # 关闭会话
  ```

### 2. Peewee
- **特点**：轻量级ORM，API简洁，易于使用
- **优势**：学习曲线平缓，代码量少，支持多种数据库
- **核心组件**：
  - Model：模型类
  - Field：字段定义
  - Database：数据库连接
  - Query：查询构建器
- **快速示例**：
  ```python
  from peewee import *

  # 创建数据库连接
  db = SqliteDatabase('example_peewee.db')  # SQLite
  # db = MySQLDatabase('testdb', user='username', password='password', host='localhost', port=3306)
  # db = PostgresqlDatabase('testdb', user='username', password='password', host='localhost', port=5432)

  # 定义模型
  class User(Model):
      name = CharField(max_length=50)
      email = CharField(max_length=100, unique=True)
      
      class Meta:
          database = db
          table_name = 'users'
      
      def __str__(self):
          return f'User(id={self.id}, name="{self.name}", email="{self.email}")'

  class Post(Model):
      title = CharField(max_length=200)
      content = TextField()
      user = ForeignKeyField(User, backref='posts')
      
      class Meta:
          database = db
          table_name = 'posts'
      
      def __str__(self):
          return f'Post(id={self.id}, title="{self.title}", user_id={self.user_id})'

  def setup_database():
      """创建表"""
      db.connect()
      db.create_tables([User, Post])

  # 1. 插入数据
  def insert_example():
      # 创建用户
      user1 = User.create(name='王五', email='wangwu@example.com')
      user2 = User.create(name='赵六', email='zhaoliu@example.com')
      
      # 创建帖子
      Post.create(title='Peewee文章1', content='这是王五的文章', user=user1)
      Post.create(title='Peewee文章2', content='这是赵六的文章', user=user2)
      
      print(f'插入成功: {user1}, {user2}')

  # 2. 查询数据
  def query_example():
      # 查询所有用户
      print("\n所有用户:")
      for user in User.select():
          print(f"{user} - 帖子数: {user.posts.count()}")
      
      # 按条件查询
      user_wangwu = User.get(User.name == '王五')
      print(f"\n王五的信息: {user_wangwu}")
      
      # 关联查询
      print("\n王五的所有帖子:")
      for post in user_wangwu.posts:
          print(f"{post}")
      
      # 复杂查询
      posts = Post.select().join(User).where(User.name == '赵六')
      print("\n赵六的帖子:")
      for post in posts:
          print(f"{post}")
      
      # 排序和分页
      sorted_posts = Post.select().order_by(Post.id.desc()).limit(2)
      print("\n排序后的帖子:")
      for post in sorted_posts:
          print(f"{post}")

  # 3. 更新数据
  def update_example():
      # 更新记录
      query = User.update(email='wangwu_new@example.com').where(User.name == '王五')
      rows_updated = query.execute()
      print(f"\n更新行数: {rows_updated}")
      
      # 验证更新
      updated_user = User.get(User.name == '王五')
      print(f"更新后的用户: {updated_user}")

  # 4. 删除数据
  def delete_example():
      # 删除帖子
      query = Post.delete().where(Post.title.contains('赵六'))
      rows_deleted = query.execute()
      print(f"\n删除帖子数: {rows_deleted}")
      
      # 删除用户
      query = User.delete().where(User.name == '赵六')
      rows_deleted = query.execute()
      print(f"删除用户数: {rows_deleted}")

  # 执行示例
  try:
      setup_database()
      
      print("=== 插入示例 ===")
      insert_example()
      
      print("\n=== 查询示例 ===")
      query_example()
      
      print("\n=== 更新示例 ===")
      update_example()
      
      print("\n=== 删除示例 ===")
      delete_example()
      
      # 再次查询验证
      print("\n=== 最终状态 ===")
      for user in User.select():
          print(f"{user}")
      
  except Exception as e:
      print(f"发生错误: {e}")
  finally:
      if not db.is_closed():
          db.close()
  ```

### 3. 原生SQL操作
- **特点**：直接使用SQL语句，完全控制查询，性能优化空间大
- **优势**：灵活性最高，适合复杂查询，学习成本低
- **常用模块**：
  - sqlite3：标准库，用于SQLite数据库
  - pymysql/mysql-connector-python：MySQL驱动
  - psycopg2：PostgreSQL驱动
- **快速示例**：
  ```python
  import sqlite3
  # import pymysql as mysql  # MySQL
  # import psycopg2 as postgres  # PostgreSQL

  def sqlite_example():
      conn = None
      try:
          # 连接数据库（如果不存在则创建）
          conn = sqlite3.connect('example_native.db')
          cursor = conn.cursor()
          
          # 1. 创建表
          cursor.execute('''
              CREATE TABLE IF NOT EXISTS users (
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT NOT NULL,
                  email TEXT NOT NULL UNIQUE
              )
          ''')
          cursor.execute('''
              CREATE TABLE IF NOT EXISTS products (
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT NOT NULL,
                  price REAL NOT NULL,
                  category TEXT
              )
          ''')
          conn.commit()
          print("表创建成功")
          
          # 2. 插入数据
          # 使用参数化查询防止SQL注入
          users_data = [
              ('张三', 'zhangsan@example.com'),
              ('李四', 'lisi@example.com'),
              ('王五', 'wangwu@example.com')
          ]
          cursor.executemany('INSERT INTO users (name, email) VALUES (?, ?)', users_data)
          conn.commit()
          print(f"插入用户数: {cursor.rowcount}")
          
          # 获取最后插入的ID
          last_id = cursor.lastrowid
          print(f"最后插入的ID: {last_id}")
          
          # 3. 查询数据
          # 简单查询
          print("\n所有用户:")
          cursor.execute('SELECT * FROM users')
          users = cursor.fetchall()
          for user in users:
              print(f"ID: {user[0]}, 姓名: {user[1]}, 邮箱: {user[2]}")
          
          # 条件查询
          print("\n查找特定用户:")
          cursor.execute('SELECT * FROM users WHERE name = ?', ('张三',))
          user = cursor.fetchone()
          if user:
              print(f"找到用户: ID={user[0]}, 姓名={user[1]}")
          
          # 4. 更新数据
          cursor.execute('UPDATE users SET email = ? WHERE name = ?', 
                        ('zhangsan_new@example.com', '张三'))
          conn.commit()
          print(f"\n更新行数: {cursor.rowcount}")
          
          # 5. 删除数据
          cursor.execute('DELETE FROM users WHERE name = ?', ('王五',))
          conn.commit()
          print(f"删除行数: {cursor.rowcount}")
          
          # 6. 复杂查询示例（假设已有products表数据）
          # 插入一些产品数据
          products_data = [
              ('笔记本电脑', 5999.99, '电子产品'),
              ('手机', 2999.99, '电子产品'),
              ('书籍', 59.99, '文具')
          ]
          cursor.executemany('INSERT INTO products (name, price, category) VALUES (?, ?, ?)', products_data)
          conn.commit()
          
          # 聚合查询
          print("\n产品类别统计:")
          cursor.execute('SELECT category, COUNT(*), AVG(price) FROM products GROUP BY category')
          results = cursor.fetchall()
          for result in results:
              print(f"类别: {result[0]}, 数量: {result[1]}, 平均价格: {result[2]:.2f}")
          
      except sqlite3.Error as e:
          print(f"SQLite错误: {e}")
          if conn:
              conn.rollback()
      finally:
          if conn:
              conn.close()
              print("\n数据库连接已关闭")

  # 执行示例
  sqlite_example()
  ```

### 4. MongoDB (PyMongo)
- **特点**：面向文档的NoSQL数据库，灵活的JSON格式存储
- **优势**：模式自由，高性能，易扩展，适合大数据和实时应用
- **核心概念**：
  - Collection：集合（类似表）
  - Document：文档（类似记录）
  - Field：字段
  - Index：索引
- **快速示例**：
  ```python
  from pymongo import MongoClient
  from pymongo.errors import PyMongoError
  from datetime import datetime

  def mongodb_example():
      client = None
      try:
          # 连接MongoDB
          # 本地连接
          client = MongoClient('mongodb://localhost:27017/')
          
          # 或远程连接
          # client = MongoClient('mongodb://username:password@host:port/')
          
          # 访问数据库
          db = client['example_db']
          
          # 访问集合
          users_collection = db['users']
          orders_collection = db['orders']
          
          # 1. 插入文档
          print("=== 插入文档 ===")
          # 单文档插入
          user1 = {
              'name': '张三',
              'email': 'zhangsan@example.com',
              'age': 28,
              'address': {
                  'city': '北京',
                  'district': '朝阳区'
              },
              'tags': ['程序员', '技术爱好者'],
              'created_at': datetime.now()
          }
          result1 = users_collection.insert_one(user1)
          print(f"插入用户1成功，ID: {result1.inserted_id}")
          
          # 多文档插入
          users = [
              {
                  'name': '李四',
                  'email': 'lisi@example.com',
                  'age': 32,
                  'created_at': datetime.now()
              },
              {
                  'name': '王五',
                  'email': 'wangwu@example.com',
                  'age': 25,
                  'created_at': datetime.now()
              }
          ]
          result2 = users_collection.insert_many(users)
          print(f"插入用户2-3成功，IDs: {result2.inserted_ids}")
          
          # 插入订单数据
          orders = [
              {
                  'user_id': result1.inserted_id,
                  'items': [{'product': '手机', 'quantity': 1, 'price': 2999.99}],
                  'total': 2999.99,
                  'status': 'completed',
                  'created_at': datetime.now()
              },
              {
                  'user_id': result2.inserted_ids[0],
                  'items': [
                      {'product': '笔记本电脑', 'quantity': 1, 'price': 5999.99},
                      {'product': '鼠标', 'quantity': 2, 'price': 99.99}
                  ],
                  'total': 6199.97,
                  'status': 'processing',
                  'created_at': datetime.now()
              }
          ]
          orders_collection.insert_many(orders)
          print("插入订单成功")
          
          # 2. 查询文档
          print("\n=== 查询文档 ===")
          # 查询单个文档
          user = users_collection.find_one({'name': '张三'})
          print(f"找到用户: {user['name']}, {user['email']}")
          
          # 查询多个文档
          print("\n所有用户:")
          for user in users_collection.find():
              print(f"- {user['name']}, {user.get('age', '未知')}岁")
          
          # 条件查询
          print("\n26岁以上的用户:")
          for user in users_collection.find({'age': {'$gt': 26}}):
              print(f"- {user['name']}, {user['age']}岁")
          
          # 投影（只返回特定字段）
          print("\n只返回用户名:")
          for user in users_collection.find({}, {'_id': 0, 'name': 1}):
              print(f"- {user['name']}")
          
          # 排序和限制
          print("\n按年龄排序的前两名用户:")
          for user in users_collection.find().sort('age', 1).limit(2):  # 1升序，-1降序
              print(f"- {user['name']}, {user['age']}岁")
          
          # 正则表达式查询
          print("\n名字包含'张'的用户:")
          for user in users_collection.find({'name': {'$regex': '张'}}):
              print(f"- {user['name']}")
          
          # 3. 更新文档
          print("\n=== 更新文档 ===")
          # 更新单个文档
          result = users_collection.update_one(
              {'name': '张三'},
              {'$set': {'email': 'zhangsan_new@example.com', 'updated_at': datetime.now()}}
          )
          print(f"更新文档数: {result.modified_count}")
          
          # 更新多个文档
          result = users_collection.update_many(
              {'age': {'$lt': 30}},
              {'$inc': {'age': 1}}  # 年龄+1
          )
          print(f"批量更新文档数: {result.modified_count}")
          
          # 4. 删除文档
          print("\n=== 删除文档 ===")
          # 删除单个文档
          result = users_collection.delete_one({'name': '王五'})
          print(f"删除文档数: {result.deleted_count}")
          
          # 删除多个文档（条件删除）
          # result = users_collection.delete_many({'age': {'$gt': 30}})
          # print(f"批量删除文档数: {result.deleted_count}")
          
          # 5. 聚合操作
          print("\n=== 聚合操作 ===")
          # 按状态统计订单
          pipeline = [
              {'$group': {'_id': '$status', 'count': {'$sum': 1}, 'total_amount': {'$sum': '$total'}}}
          ]
          results = orders_collection.aggregate(pipeline)
          print("订单状态统计:")
          for result in results:
              print(f"状态: {result['_id']}, 数量: {result['count']}, 总金额: {result['total_amount']:.2f}")
          
          # 6. 创建索引
          print("\n=== 创建索引 ===")
          users_collection.create_index('email', unique=True)
          users_collection.create_index('name')
          print("索引创建成功")
          
          # 列出索引
          indexes = users_collection.list_indexes()
          print("集合索引:")
          for idx in indexes:
              print(idx)
          
      except PyMongoError as e:
          print(f"MongoDB错误: {e}")
      finally:
          if client:
              client.close()
              print("\nMongoDB连接已关闭")

  # 执行示例
  mongodb_example()
  ```

### 5. Redis (redis-py)
- **特点**：高性能键值存储，支持多种数据结构
- **优势**：内存数据库，极高性能，支持持久化，发布订阅，事务等
- **核心数据结构**：
  - String：字符串
  - List：列表
  - Hash：哈希表
  - Set：集合
  - Sorted Set：有序集合
- **快速示例**：
  ```python
  import redis
  from redis import RedisError
  import json
  from datetime import datetime, timedelta

  def redis_example():
      r = None
      try:
          # 连接Redis
          r = redis.Redis(
              host='localhost',
              port=6379,
              db=0,  # 默认数据库
              decode_responses=True  # 自动解码为字符串
          )
          
          # 测试连接
          pong = r.ping()
          print(f"Redis连接成功: {pong}")
          
          # 1. String类型操作
          print("\n=== String操作 ===")
          # 设置键值对
          r.set('user:1:name', '张三')
          r.set('user:1:email', 'zhangsan@example.com')
          
          # 设置过期时间（5秒后过期）
          r.setex('temp:message', 5, '这是临时消息')
          
          # 获取值
          name = r.get('user:1:name')
          email = r.get('user:1:email')
          print(f"用户1: 姓名={name}, 邮箱={email}")
          
          # 自增
          r.set('counter', 1)
          r.incr('counter')
          r.incrby('counter', 5)
          print(f"计数器值: {r.get('counter')}")
          
          # 2. Hash类型操作
          print("\n=== Hash操作 ===")
          # 设置哈希表字段
          r.hset('user:2', mapping={
              'name': '李四',
              'email': 'lisi@example.com',
              'age': 30,
              'city': '北京'
          })
          
          # 获取单个字段
          user_name = r.hget('user:2', 'name')
          print(f"用户2姓名: {user_name}")
          
          # 获取所有字段
          user_data = r.hgetall('user:2')
          print(f"用户2完整信息: {user_data}")
          
          # 检查字段是否存在
          exists = r.hexists('user:2', 'phone')
          print(f"用户2有电话字段: {exists}")
          
          # 3. List类型操作
          print("\n=== List操作 ===")
          # 左侧插入
          r.lpush('tasks', '任务3', '任务2', '任务1')
          
          # 右侧插入
          r.rpush('tasks', '任务4', '任务5')
          
          # 获取列表长度
          length = r.llen('tasks')
          print(f"任务列表长度: {length}")
          
          # 获取所有元素
          tasks = r.lrange('tasks', 0, -1)
          print(f"所有任务: {tasks}")
          
          # 弹出元素
          task1 = r.lpop('tasks')  # 左侧弹出
          task5 = r.rpop('tasks')  # 右侧弹出
          print(f"弹出任务: 左侧={task1}, 右侧={task5}")
          
          # 4. Set类型操作
          print("\n=== Set操作 ===")
          # 添加元素
          r.sadd('tags', 'python', 'java', 'golang', 'javascript')
          
          # 检查元素是否存在
          has_python = r.sismember('tags', 'python')
          print(f"集合包含python: {has_python}")
          
          # 获取所有元素
          all_tags = r.smembers('tags')
          print(f"所有标签: {all_tags}")
          
          # 集合操作
          r.sadd('frontend_tags', 'javascript', 'html', 'css', 'python')
          intersection = r.sinter('tags', 'frontend_tags')  # 交集
          union = r.sunion('tags', 'frontend_tags')  # 并集
          print(f"交集: {intersection}")
          print(f"并集: {union}")
          
          # 5. Sorted Set类型操作
          print("\n=== Sorted Set操作 ===")
          # 添加带分数的元素
          r.zadd('scores', {
              '张三': 85,
              '李四': 92,
              '王五': 78,
              '赵六': 95
          })
          
          # 按分数排序获取
          ranking = r.zrange('scores', 0, -1, withscores=True)  # 升序
          print(f"分数排名（升序）:")
          for name, score in ranking:
              print(f"- {name}: {score}")
          
          # 降序获取前两名
          top_students = r.zrevrange('scores', 0, 1, withscores=True)
          print(f"\n分数最高的两名:")
          for name, score in top_students:
              print(f"- {name}: {score}")
          
          # 分数范围内的元素
          mid_students = r.zrangebyscore('scores', 80, 90, withscores=True)
          print(f"\n分数在80-90之间的学生:")
          for name, score in mid_students:
              print(f"- {name}: {score}")
          
          # 6. JSON数据存储
          print("\n=== JSON数据存储 ===")
          # 存储JSON数据
          user_data = {
              'id': 3,
              'name': '王五',
              'email': 'wangwu@example.com',
              'roles': ['admin', 'user'],
              'created_at': datetime.now().isoformat()
          }
          r.set('user:3', json.dumps(user_data))
          
          # 读取JSON数据
          user_json = r.get('user:3')
          loaded_user = json.loads(user_json)
          print(f"用户3信息: {loaded_user}")
          
          # 7. 事务操作
          print("\n=== 事务操作 ===")
          pipe = r.pipeline()
          pipe.multi()
          pipe.incr('transaction:counter')
          pipe.set('transaction:last_update', datetime.now().isoformat())
          pipe.hset('transaction:data', 'status', 'completed')
          results = pipe.execute()
          print(f"事务结果: {results}")
          
          # 8. 发布订阅
          print("\n=== 发布订阅 ===")
          # 注意：在实际使用中，发布和订阅通常在不同的连接或线程中
          # 这里仅作演示
          r.publish('notifications', '这是一条通知消息')
          print("消息已发布到notifications频道")
          
      except RedisError as e:
          print(f"Redis错误: {e}")
      finally:
          if r:
              # 清理示例数据
              keys = r.keys('user:*') + r.keys('temp:*') + r.keys('counter') + \
                    r.keys('tasks') + r.keys('tags') + r.keys('frontend_tags') + \
                    r.keys('scores') + r.keys('transaction:*')
              if keys:
                  r.delete(*keys)
                  print("\n已清理示例数据")
              print("Redis连接已关闭")

  # 执行示例
  redis_example()
  ```

## 常见面试问题

1. **SQLAlchemy中的Engine、Session、Model分别是什么？**
   - Engine：数据库连接池和执行引擎，处理与数据库的低级连接
   - Session：会话对象，管理事务和对象的生命周期
   - Model：数据模型，定义数据库表结构和业务逻辑

2. **ORM的优缺点是什么？**
   - 优点：
     - 开发效率高，减少样板代码
     - 面向对象编程更符合直觉
     - 数据库迁移和切换更容易
     - 防止SQL注入（参数化查询）
   - 缺点：
     - 复杂查询可能难以优化
     - 学习曲线较陡峭
     - 性能开销（相比原生SQL）

3. **什么是连接池？为什么使用连接池？**
   - 连接池：预创建并维护一组数据库连接的缓存
   - 原因：
     - 减少连接创建和销毁的开销
     - 控制并发连接数，防止数据库过载
     - 提高应用响应速度
     - 管理连接生命周期和错误重试

4. **数据库事务的四大特性（ACID）是什么？**
   - 原子性（Atomicity）：事务是不可分割的工作单位
   - 一致性（Consistency）：事务前后数据保持一致状态
   - 隔离性（Isolation）：多个事务并发执行时互不干扰
   - 持久性（Durability）：事务一旦提交，结果永久保存

5. **NoSQL数据库与关系型数据库的区别？**
   - 数据模型：NoSQL灵活（文档、键值等），关系型严格（表结构）
   - 扩展性：NoSQL水平扩展更容易，关系型垂直扩展为主
   - 事务支持：关系型完整ACID，NoSQL通常弱化一致性
   - 查询语言：关系型使用SQL，NoSQL各有接口
   - 使用场景：关系型适合结构化数据和复杂查询，NoSQL适合大数据和高并发

## 最佳实践

1. **选择合适的ORM框架**：
   - 复杂项目：SQLAlchemy功能全面
   - 轻量级项目：Peewee简单易用
   - 性能关键：考虑原生SQL或部分使用ORM

2. **数据库连接管理**：
   - 总是使用连接池
   - 确保连接正确关闭（使用上下文管理器或try-finally）
   - 设置合理的连接超时和最大连接数

3. **SQL注入防护**：
   - 始终使用参数化查询
   - 避免字符串拼接SQL
   - 验证和清理用户输入

4. **性能优化**：
   - 合理使用索引
   - 避免N+1查询问题
   - 只查询需要的字段
   - 批量操作代替单条操作
   - 使用分页处理大数据集

5. **事务处理**：
   - 明确事务边界
   - 事务尽可能小，减少锁定时间
   - 处理异常时记得回滚
   - 使用上下文管理器管理事务（如Python的with语句）

6. **数据安全**：
   - 敏感数据加密存储
   - 实现访问控制和权限检查
   - 定期备份数据
   - 限制数据库用户权限

## 快速入门提示

- 先学习一种关系型数据库（如MySQL或SQLite）的基本操作
- 了解SQL基本语法（SELECT、INSERT、UPDATE、DELETE、JOIN等）
- 然后学习一种ORM框架，从简单的CRUD开始
- 掌握事务管理和错误处理
- 学习连接池配置和使用
- 了解NoSQL数据库的基本概念和使用场景
- 学习数据库设计的基本原则（如规范化）
- 尝试结合Web框架（如Flask或Django）使用数据库