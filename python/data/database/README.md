# Python数据库操作知识点

## 核心概念速查

### 1. Python数据库操作概述
- **DB-API 2.0**：Python数据库API规范，定义了数据库连接的标准接口
- **ORM**：对象关系映射(Object Relational Mapping)，将数据库表映射为Python对象
- **主要数据库驱动**：
  - SQLite: sqlite3（内置）
  - PostgreSQL: psycopg2, asyncpg
  - MySQL: mysql-connector-python, PyMySQL
  - MongoDB: pymongo（NoSQL）

### 2. 原生数据库连接（DB-API）
```python
import sqlite3

# 连接到SQLite数据库（如果不存在会自动创建）
conn = sqlite3.connect('example.db')
cursor = conn.cursor()

# 创建表
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        age INTEGER
    )
''')

# 插入数据
cursor.execute(
    "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
    ("Alice", "alice@example.com", 25)
)

# 批量插入
users_data = [
    ("Bob", "bob@example.com", 30),
    ("Charlie", "charlie@example.com", 35),
    ("Diana", "diana@example.com", 28)
]
cursor.executemany(
    "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
    users_data
)

# 提交事务
conn.commit()

# 查询数据
cursor.execute("SELECT * FROM users WHERE age > ?", (25,))
rows = cursor.fetchall()
for row in rows:
    print(row)

# 使用参数化查询防止SQL注入
def get_user_by_email(email):
    cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
    return cursor.fetchone()

# 更新数据
cursor.execute(
    "UPDATE users SET age = ? WHERE name = ?",
    (26, "Alice")
)

# 删除数据
cursor.execute("DELETE FROM users WHERE name = ?", ("Bob",))

# 关闭连接
conn.close()
```

### 3. 上下文管理器方式操作数据库
```python
import sqlite3

# 使用with语句自动管理连接
def create_user(name, email, age):
    with sqlite3.connect('example.db') as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                age INTEGER
            )
        ''')
        cursor.execute(
            "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
            (name, email, age)
        )
        # with语句会自动commit或rollback

# 查询数据并返回字典形式
def dict_factory(cursor, row):
    """将查询结果转换为字典"""
    columns = [col[0] for col in cursor.description]
    return dict(zip(columns, row))

def get_all_users():
    with sqlite3.connect('example.db') as conn:
        conn.row_factory = dict_factory
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users")
        return cursor.fetchall()

# 使用示例
users = get_all_users()
for user in users:
    print(f"{user['name']} ({user['email']}) - {user['age']} years old")
```

### 4. SQLAlchemy Core（SQL表达式语言）
```python
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, select, insert, update, delete
from sqlalchemy.sql import text

# 创建引擎
engine = create_engine('sqlite:///example.db', echo=True)

# 定义表结构
metadata = MetaData()

users_table = Table(
    'users', metadata,
    Column('id', Integer, primary_key=True),
    Column('name', String(50), nullable=False),
    Column('email', String(100), nullable=False, unique=True),
    Column('age', Integer)
)

# 创建表
metadata.create_all(engine)

# 插入数据
with engine.connect() as conn:
    # 插入单条记录
    stmt = insert(users_table).values(
        name='Alice',
        email='alice@example.com',
        age=25
    )
    result = conn.execute(stmt)
    
    # 批量插入
    stmt = insert(users_table)
    conn.execute(stmt, [
        {'name': 'Bob', 'email': 'bob@example.com', 'age': 30},
        {'name': 'Charlie', 'email': 'charlie@example.com', 'age': 35}
    ])
    
    conn.commit()

# 查询数据
with engine.connect() as conn:
    # 简单查询
    stmt = select(users_table)
    result = conn.execute(stmt)
    for row in result:
        print(row)
    
    # 条件查询
    stmt = select(users_table).where(users_table.c.age > 25)
    result = conn.execute(stmt)
    for row in result:
        print(f"User: {row.name}, Age: {row.age}")
    
    # 使用文本SQL
    result = conn.execute(text("SELECT * FROM users WHERE age > :age"), age=25)
    for row in result:
        print(row)

# 更新数据
with engine.connect() as conn:
    stmt = update(users_table).where(
        users_table.c.name == 'Alice'
    ).values(age=26)
    result = conn.execute(stmt)
    print(f"Updated {result.rowcount} rows")
    conn.commit()

# 删除数据
with engine.connect() as conn:
    stmt = delete(users_table).where(users_table.c.name == 'Bob')
    result = conn.execute(stmt)
    print(f"Deleted {result.rowcount} rows")
    conn.commit()
```

### 5. SQLAlchemy ORM
```python
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

# 创建基类
Base = declarative_base()

# 定义模型
class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    age = Column(Integer)
    
    # 关系
    posts = relationship("Post", back_populates="author")
    
    def __repr__(self):
        return f"<User(name='{self.name}', email='{self.email}', age={self.age})>"

class Post(Base):
    __tablename__ = 'posts'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    content = Column(String)
    user_id = Column(Integer, ForeignKey('users.id'))
    
    # 关系
    author = relationship("User", back_populates="posts")
    
    def __repr__(self):
        return f"<Post(title='{self.title}')>"

# 创建引擎和会话
engine = create_engine('sqlite:///example.db', echo=True)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)

# CRUD操作
def crud_operations():
    # 创建会话
    session = Session()
    
    try:
        # 创建(C)
        new_user = User(name='Alice', email='alice@example.com', age=25)
        session.add(new_user)
        session.commit()
        
        # 批量创建
        users = [
            User(name='Bob', email='bob@example.com', age=30),
            User(name='Charlie', email='charlie@example.com', age=35)
        ]
        session.add_all(users)
        session.commit()
        
        # 读取(R)
        # 查询所有用户
        all_users = session.query(User).all()
        print("All users:", all_users)
        
        # 条件查询
        young_users = session.query(User).filter(User.age < 30).all()
        print("Young users:", young_users)
        
        # 按ID查询
        user = session.query(User).get(1)
        print("User by ID:", user)
        
        # 模糊查询
        users_with_alice = session.query(User).filter(User.name.like('%Alice%')).all()
        print("Users with Alice:", users_with_alice)
        
        # 更新(U)
        user_to_update = session.query(User).filter(User.name == 'Alice').first()
        if user_to_update:
            user_to_update.age = 26
            session.commit()
            print("User updated:", user_to_update)
        
        # 删除(D)
        user_to_delete = session.query(User).filter(User.name == 'Bob').first()
        if user_to_delete:
            session.delete(user_to_delete)
            session.commit()
            print("User deleted")
            
        # 关系操作
        author = session.query(User).filter(User.name == 'Alice').first()
        if author:
            new_post = Post(
                title="My First Post",
                content="This is the content of my first post.",
                author=author
            )
            session.add(new_post)
            session.commit()
            
            # 查询带有关系的数据
            posts = session.query(Post).all()
            for post in posts:
                print(f"Post: {post.title} by {post.author.name}")
                
    except Exception as e:
        session.rollback()
        print(f"Error: {e}")
    finally:
        session.close()

# 使用上下文管理器
from contextlib import contextmanager

@contextmanager
def get_session():
    session = Session()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

def better_crud_operations():
    # 创建用户
    with get_session() as session:
        user = User(name='David', email='david@example.com', age=40)
        session.add(user)
    
    # 查询用户
    with get_session() as session:
        users = session.query(User).filter(User.age > 25).all()
        for user in users:
            print(user)
```

### 6. 异步数据库操作（asyncpg示例）
```python
import asyncio
import asyncpg

# 异步连接到PostgreSQL
async def async_database_operations():
    # 创建连接池
    pool = await asyncpg.create_pool(
        host='localhost',
        port=5432,
        user='user',
        password='password',
        database='dbname'
    )
    
    async with pool.acquire() as connection:
        # 创建表
        await connection.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                age INTEGER
            )
        ''')
        
        # 插入数据
        await connection.execute(
            "INSERT INTO users (name, email, age) VALUES ($1, $2, $3)",
            "Alice", "alice@example.com", 25
        )
        
        # 批量插入
        await connection.executemany(
            "INSERT INTO users (name, email, age) VALUES ($1, $2, $3)",
            [
                ("Bob", "bob@example.com", 30),
                ("Charlie", "charlie@example.com", 35)
            ]
        )
        
        # 查询数据
        rows = await connection.fetch("SELECT * FROM users WHERE age > $1", 25)
        for row in rows:
            print(f"User: {row['name']}, Email: {row['email']}, Age: {row['age']}")
        
        # 更新数据
        updated_count = await connection.execute(
            "UPDATE users SET age = $1 WHERE name = $2",
            26, "Alice"
        )
        print(f"Updated {updated_count} rows")
        
        # 删除数据
        deleted_count = await connection.execute(
            "DELETE FROM users WHERE name = $1",
            "Bob"
        )
        print(f"Deleted {deleted_count} rows")
    
    # 关闭连接池
    await pool.close()

# 运行异步函数
# asyncio.run(async_database_operations())
```

### 7. 数据库迁移（Alembic）
```python
# alembic.ini (配置文件示例)
"""
[alembic]
script_location = alembic
sqlalchemy.url = sqlite:///example.db

[loggers]
keys = root,sqlalchemy,alembic

[handlers]
keys = console

[formatters]
keys = generic

[logger_root]
level = WARN
handlers = console
qualname =

[logger_sqlalchemy]
level = WARN
handlers = console
qualname = sqlalchemy.engine

[logger_alembic]
level = INFO
handlers = console
qualname = alembic

[handler_console]
class = StreamHandler
args = (sys.stderr,)
level = NOTSET
formatter = generic

[formatter_generic]
format = %(levelname)-5.5s [%(name)s] %(message)s
datefmt = %H:%M:%S
"""

# alembic/env.py (环境配置)
"""
from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
from myapp.models import Base  # 导入你的模型

config = context.config
fileConfig(config.config_file_name)
target_metadata = Base.metadata

def run_migrations_offline():
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
"""

# 创建迁移脚本示例
"""
# Revision ID: abc123
# Revises: 
# Create Date: 2023-01-01 12:00:00

from alembic import op
import sqlalchemy as sa

revision = 'abc123'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(length=50), nullable=False),
        sa.Column('email', sa.String(length=100), nullable=False),
        sa.Column('age', sa.Integer(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email')
    )

def downgrade():
    op.drop_table('users')
"""
```

## 常见面试问题

### 1. SQL注入是什么？如何防止？
答：SQL注入是一种安全漏洞，攻击者通过在输入中插入恶意SQL代码来操纵数据库查询。

```python
import sqlite3

# 危险的做法 - 容易受到SQL注入攻击
def vulnerable_login(username, password):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    # 危险！直接拼接用户输入到SQL查询中
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result

# 如果用户输入: username = "admin'; DROP TABLE users; --", password = "anything"
# 实际执行的查询变为:
# SELECT * FROM users WHERE username='admin'; DROP TABLE users; --' AND password='anything'

# 安全的做法 - 使用参数化查询
def secure_login(username, password):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    
    # 安全！使用参数占位符
    query = "SELECT * FROM users WHERE username=? AND password=?"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()
    conn.close()
    return result

# 使用SQLAlchemy ORM也是安全的
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

def orm_login(username, password):
    engine = create_engine('sqlite:///example.db')
    Session = sessionmaker(bind=engine)
    session = Session()
    
    # ORM自动处理参数化查询
    user = session.query(User).filter(
        User.username == username,
        User.password == password
    ).first()
    
    session.close()
    return user
```

### 2. 事务是什么？ACID特性是什么？
答：事务是数据库操作的逻辑单元，要么全部成功，要么全部失败。

ACID特性：
- **Atomicity（原子性）**：事务是不可分割的工作单位
- **Consistency（一致性）**：事务执行前后数据保持一致性状态
- **Isolation（隔离性）**：并发事务之间相互隔离
- **Durability（持久性）**：事务一旦提交，对数据库的改变是永久的

```python
import sqlite3

def transfer_money(from_account, to_account, amount):
    conn = sqlite3.connect('bank.db')
    cursor = conn.cursor()
    
    try:
        # 开始事务
        conn.execute("BEGIN")
        
        # 检查转出账户余额
        cursor.execute(
            "SELECT balance FROM accounts WHERE account_id=?", 
            (from_account,)
        )
        balance = cursor.fetchone()[0]
        
        if balance < amount:
            raise Exception("余额不足")
        
        # 扣款
        cursor.execute(
            "UPDATE accounts SET balance = balance - ? WHERE account_id=?",
            (amount, from_account)
        )
        
        # 入账
        cursor.execute(
            "UPDATE accounts SET balance = balance + ? WHERE account_id=?",
            (amount, to_account)
        )
        
        # 提交事务
        conn.commit()
        print("转账成功")
        
    except Exception as e:
        # 回滚事务
        conn.rollback()
        print(f"转账失败: {e}")
    finally:
        conn.close()

# 使用上下文管理器的事务处理
from contextlib import contextmanager

@contextmanager
def transaction(connection):
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise

def better_transfer_money(from_account, to_account, amount):
    conn = sqlite3.connect('bank.db')
    
    with transaction(conn):
        cursor = conn.cursor()
        
        # 检查余额
        cursor.execute(
            "SELECT balance FROM accounts WHERE account_id=?", 
            (from_account,)
        )
        balance = cursor.fetchone()[0]
        
        if balance < amount:
            raise Exception("余额不足")
        
        # 扣款
        cursor.execute(
            "UPDATE accounts SET balance = balance - ? WHERE account_id=?",
            (amount, from_account)
        )
        
        # 入账
        cursor.execute(
            "UPDATE accounts SET balance = balance + ? WHERE account_id=?",
            (amount, to_account)
        )
        
    conn.close()
```

### 3. SQLAlchemy Core和ORM有什么区别？
答：
- **Core**：提供SQL表达式语言，更接近原生SQL，性能更好
- **ORM**：提供对象关系映射，更面向对象，开发效率更高

```python
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, select
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# SQLAlchemy Core方式
engine = create_engine('sqlite:///example.db')
metadata = MetaData()

users_table = Table(
    'users', metadata,
    Column('id', Integer, primary_key=True),
    Column('name', String(50)),
    Column('email', String(100))
)

# 查询
with engine.connect() as conn:
    stmt = select(users_table).where(users_table.c.name == 'Alice')
    result = conn.execute(stmt)
    for row in result:
        print(row)  # 返回Row对象

# SQLAlchemy ORM方式
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    email = Column(String(100))

engine = create_engine('sqlite:///example.db')
Session = sessionmaker(bind=engine)
session = Session()

# 查询
users = session.query(User).filter(User.name == 'Alice').all()
for user in users:
    print(user)  # 返回User对象
    print(user.name, user.email)

session.close()
```

### 4. 数据库连接池是什么？为什么需要？
答：数据库连接池是预先创建一组数据库连接并复用它们的技术，避免频繁创建和销毁连接的开销。

```python
import sqlite3
from queue import Queue
import threading
import time

# 简单的连接池实现
class ConnectionPool:
    def __init__(self, database, max_connections=10):
        self.database = database
        self.max_connections = max_connections
        self.pool = Queue(maxsize=max_connections)
        self.lock = threading.Lock()
        
        # 预先创建连接
        for _ in range(max_connections):
            conn = sqlite3.connect(database, check_same_thread=False)
            self.pool.put(conn)
    
    def get_connection(self):
        return self.pool.get()
    
    def release_connection(self, conn):
        self.pool.put(conn)
    
    def close_all(self):
        while not self.pool.empty():
            conn = self.pool.get()
            conn.close()

# 使用连接池
pool = ConnectionPool('example.db', max_connections=5)

def db_operation():
    conn = pool.get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users")
        result = cursor.fetchall()
        time.sleep(1)  # 模拟处理时间
        return result
    finally:
        pool.release_connection(conn)

# 使用SQLAlchemy连接池
from sqlalchemy import create_engine

# SQLAlchemy自带连接池
engine = create_engine(
    'sqlite:///example.db',
    pool_size=10,          # 连接池大小
    max_overflow=20,       # 超出pool_size后最多创建的连接数
    pool_timeout=30,       # 获取连接的超时时间
    pool_recycle=3600      # 连接回收时间
)

# 使用第三方连接池（如DBUtils）
# pip install DBUtils
from dbutils.pooled_db import PooledDB
import sqlite3

pool = PooledDB(
    creator=sqlite3,
    maxconnections=10,
    database='example.db'
)

def pooled_operation():
    conn = pool.connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users")
        return cursor.fetchall()
    finally:
        conn.close()  # 返回连接池而不是真正关闭
```

### 5. 乐观锁和悲观锁有什么区别？
答：
- **悲观锁**：假设会发生冲突，锁定数据后再操作
- **乐观锁**：假设不会发生冲突，操作时检查数据是否被修改

```python
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import StaleDataError

Base = declarative_base()

# 悲观锁示例
class UserWithLock(Base):
    __tablename__ = 'users_locked'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    email = Column(String(100))
    version = Column(Integer, default=0)  # 乐观锁版本号

# 悲观锁 - 使用SELECT FOR UPDATE
def pessimistic_lock_example(user_id):
    engine = create_engine('sqlite:///example.db')
    Session = sessionmaker(bind=engine)
    session = Session()
    
    try:
        # 悲观锁 - 锁定行直到事务结束
        user = session.query(UserWithLock).filter(
            UserWithLock.id == user_id
        ).with_for_update().first()
        
        if user:
            user.email = "newemail@example.com"
            session.commit()
            print("更新成功")
        else:
            print("用户不存在")
    except Exception as e:
        session.rollback()
        print(f"错误: {e}")
    finally:
        session.close()

# 乐观锁 - 使用版本号
def optimistic_lock_example(user_id, new_email):
    engine = create_engine('sqlite:///example.db')
    Session = sessionmaker(bind=engine)
    session = Session()
    
    try:
        # 获取用户和版本号
        user = session.query(UserWithLock).filter(
            UserWithLock.id == user_id
        ).first()
        
        if not user:
            print("用户不存在")
            return
            
        original_version = user.version
        
        # 执行更新操作
        user.email = new_email
        user.version = original_version + 1
        
        # 更新时检查版本号是否匹配
        updated_rows = session.query(UserWithLock).filter(
            UserWithLock.id == user_id,
            UserWithLock.version == original_version
        ).update({
            UserWithLock.email: new_email,
            UserWithLock.version: original_version + 1
        })
        
        if updated_rows == 0:
            raise StaleDataError("数据已被其他用户修改")
            
        session.commit()
        print("更新成功")
        
    except StaleDataError:
        session.rollback()
        print("数据已被其他用户修改，请刷新后重试")
    except Exception as e:
        session.rollback()
        print(f"错误: {e}")
    finally:
        session.close()
```

## 最佳实践

### 1. 连接管理最佳实践
```python
import sqlite3
from contextlib import contextmanager
import logging

# 使用上下文管理器确保连接正确关闭
@contextmanager
def get_db_connection(db_path):
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row  # 返回字典形式的行
        yield conn
    except Exception as e:
        if conn:
            conn.rollback()
        logging.error(f"数据库操作错误: {e}")
        raise
    finally:
        if conn:
            conn.close()

# 使用示例
def get_user_count():
    with get_db_connection('example.db') as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM users")
        result = cursor.fetchone()
        return result['count']
```

### 2. 错误处理和日志记录
```python
import sqlite3
import logging
from typing import List, Dict, Any

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DatabaseManager:
    def __init__(self, db_path: str):
        self.db_path = db_path
    
    def execute_query(self, query: str, params: tuple = ()) -> List[Dict[str, Any]]:
        """执行查询并返回结果"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.row_factory = sqlite3.Row
                cursor = conn.cursor()
                cursor.execute(query, params)
                rows = cursor.fetchall()
                return [dict(row) for row in rows]
        except sqlite3.Error as e:
            logger.error(f"数据库查询错误: {e}")
            logger.error(f"查询: {query}")
            logger.error(f"参数: {params}")
            raise
    
    def execute_update(self, query: str, params: tuple = ()) -> int:
        """执行更新操作并返回影响行数"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute(query, params)
                return cursor.rowcount
        except sqlite3.Error as e:
            logger.error(f"数据库更新错误: {e}")
            logger.error(f"查询: {query}")
            logger.error(f"参数: {params}")
            raise

# 使用示例
db = DatabaseManager('example.db')

try:
    users = db.execute_query("SELECT * FROM users WHERE age > ?", (25,))
    updated_count = db.execute_update(
        "UPDATE users SET age = ? WHERE name = ?", 
        (26, "Alice")
    )
    logger.info(f"更新了 {updated_count} 行")
except Exception as e:
    logger.error(f"操作失败: {e}")
```

### 3. 性能优化技巧
```python
import sqlite3
from typing import List, Tuple

# 1. 批量操作
def batch_insert_users(users: List[Tuple[str, str, int]]):
    """批量插入用户数据"""
    with sqlite3.connect('example.db') as conn:
        cursor = conn.cursor()
        # 使用executemany进行批量插入
        cursor.executemany(
            "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
            users
        )

# 2. 预编译语句
class OptimizedDatabase:
    def __init__(self, db_path: str):
        self.conn = sqlite3.connect(db_path)
        # 预编译常用语句
        self.insert_stmt = self.conn.prepare(
            "INSERT INTO users (name, email, age) VALUES (?, ?, ?)"
        )
        self.select_stmt = self.conn.prepare(
            "SELECT * FROM users WHERE age > ?"
        )
    
    def insert_user(self, name: str, email: str, age: int):
        self.insert_stmt.execute((name, email, age))
    
    def get_young_users(self, min_age: int):
        return self.select_stmt.fetchall((min_age,))

# 3. 索引优化
def create_indexes():
    """创建索引优化查询性能"""
    with sqlite3.connect('example.db') as conn:
        cursor = conn.cursor()
        # 为经常查询的列创建索引
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_users_email ON users(email)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_users_age ON users(age)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_users_name ON users(name)")

# 4. 分页查询
def get_users_paginated(page: int, page_size: int = 10):
    """分页获取用户数据"""
    offset = (page - 1) * page_size
    with sqlite3.connect('example.db') as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM users LIMIT ? OFFSET ?",
            (page_size, offset)
        )
        return cursor.fetchall()
```

### 4. 安全最佳实践
```python
import hashlib
import secrets
from typing import Optional

# 1. 密码哈希和盐值
def hash_password(password: str, salt: Optional[str] = None) -> tuple:
    """哈希密码并返回盐值"""
    if salt is None:
        salt = secrets.token_hex(16)
    
    # 使用PBKDF2进行密码哈希
    pwdhash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt.encode('ascii'),
        100000  # 迭代次数
    )
    return pwdhash.hex(), salt

def verify_password(stored_password: str, salt: str, provided_password: str) -> bool:
    """验证密码"""
    pwdhash, _ = hash_password(provided_password, salt)
    return pwdhash == stored_password

# 2. 防止SQL注入
class SecureDatabase:
    def __init__(self, db_path: str):
        self.db_path = db_path
    
    def safe_query(self, table: str, conditions: dict) -> list:
        """安全的动态查询"""
        # 白名单验证表名
        allowed_tables = ['users', 'posts', 'comments']
        if table not in allowed_tables:
            raise ValueError("不允许的表名")
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # 构建安全的WHERE子句
            where_clauses = []
            params = []
            
            for column, value in conditions.items():
                # 白名单验证列名
                allowed_columns = ['id', 'name', 'email', 'age']
                if column not in allowed_columns:
                    continue
                    
                where_clauses.append(f"{column} = ?")
                params.append(value)
            
            if not where_clauses:
                query = f"SELECT * FROM {table}"
            else:
                query = f"SELECT * FROM {table} WHERE {' AND '.join(where_clauses)}"
            
            cursor.execute(query, params)
            return cursor.fetchall()

# 3. 输入验证
import re

def validate_email(email: str) -> bool:
    """验证邮箱格式"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_username(username: str) -> bool:
    """验证用户名格式"""
    # 用户名只能包含字母、数字和下划线，长度3-20
    pattern = r'^[a-zA-Z0-9_]{3,20}$'
    return re.match(pattern, username) is not None

# 4. 敏感信息处理
import os
from cryptography.fernet import Fernet

class SecureDataManager:
    def __init__(self):
        # 从环境变量获取密钥
        key = os.environ.get('ENCRYPTION_KEY')
        if not key:
            key = Fernet.generate_key()
            print(f"生成新密钥: {key.decode()}")
        self.cipher_suite = Fernet(key)
    
    def encrypt_data(self, data: str) -> bytes:
        """加密数据"""
        return self.cipher_suite.encrypt(data.encode())
    
    def decrypt_data(self, encrypted_data: bytes) -> str:
        """解密数据"""
        return self.cipher_suite.decrypt(encrypted_data).decode()
```

## 快速入门提示

1. **环境搭建**：
   ```bash
   # 安装常用的数据库驱动
   pip install sqlite3  # Python内置，无需安装
   pip install psycopg2-binary  # PostgreSQL
   pip install mysql-connector-python  # MySQL
   pip install pymongo  # MongoDB
   
   # 安装ORM工具
   pip install sqlalchemy
   pip install alembic  # 数据库迁移工具
   
   # 安装连接池
   pip install dbutils
   ```

2. **学习路径**：
   ```python
   # 第一步：掌握原生数据库操作
   import sqlite3
   
   # 连接数据库
   conn = sqlite3.connect('example.db')
   cursor = conn.cursor()
   
   # 创建表
   cursor.execute('''CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)''')
   
   # 插入数据
   cursor.execute("INSERT INTO users (name) VALUES (?)", ("Alice",))
   conn.commit()
   
   # 查询数据
   cursor.execute("SELECT * FROM users")
   print(cursor.fetchall())
   
   conn.close()
   
   # 第二步：学习SQLAlchemy Core
   from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String
   
   engine = create_engine('sqlite:///example.db')
   metadata = MetaData()
   
   users = Table('users', metadata,
                 Column('id', Integer, primary_key=True),
                 Column('name', String(50)))
   
   metadata.create_all(engine)
   
   # 第三步：学习SQLAlchemy ORM
   from sqlalchemy.ext.declarative import declarative_base
   from sqlalchemy.orm import sessionmaker
   
   Base = declarative_base()
   
   class User(Base):
       __tablename__ = 'users'
       id = Column(Integer, primary_key=True)
       name = Column(String(50))
   
   # 第四步：学习数据库迁移
   # alembic init alembic
   # alembic revision --autogenerate -m "initial"
   # alembic upgrade head
   ```

3. **实践项目建议**：
   - 构建一个简单的博客系统
   - 实现用户认证和授权
   - 开发一个任务管理系统
   - 创建电商产品的库存管理

4. **推荐资源**：
   - SQLAlchemy官方文档
   - 《Essential SQLAlchemy》书籍
   - 数据库系统概念（第七版）
   - 各数据库官方文档（PostgreSQL, MySQL等）