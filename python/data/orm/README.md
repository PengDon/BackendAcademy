# Python ORM（对象关系映射）知识点

## 核心概念速查

### 1. ORM概述
- **定义**：ORM（Object Relational Mapping）是一种程序技术，用于实现面向对象编程语言里不同类型系统的数据之间的转换
- **目的**：让开发者可以用面向对象的方式来操作数据库，而不需要直接编写SQL语句
- **优势**：
  - 提高开发效率
  - 减少SQL编写错误
  - 提供数据库无关性
  - 更好的代码组织和维护性
- **劣势**：
  - 性能可能不如原生SQL
  - 复杂查询可能难以表达
  - 学习成本

### 2. 主流Python ORM框架
- **SQLAlchemy**：功能最全面，支持Core和ORM两层
- **Django ORM**：Django框架内置，易用性强
- **Peewee**：轻量级，适合小型项目
- **Tortoise ORM**：异步ORM，专为asyncio设计
- **MongoEngine**：专门用于MongoDB的ORM

### 3. SQLAlchemy ORM详解

#### 基础模型定义
```python
from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime

# 创建基类
Base = declarative_base()

# 定义用户模型
class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    username = Column(String(80), unique=True, nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    password_hash = Column(String(128), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系定义
    posts = relationship("Post", back_populates="author", cascade="all, delete-orphan")
    comments = relationship("Comment", back_populates="author")
    
    def __repr__(self):
        return f"<User(username='{self.username}', email='{self.email}')>"

# 定义文章模型
class Post(Base):
    __tablename__ = 'posts'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    
    # 关系定义
    author = relationship("User", back_populates="posts")
    comments = relationship("Comment", back_populates="post", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Post(title='{self.title}')>"

# 定义评论模型
class Comment(Base):
    __tablename__ = 'comments'
    
    id = Column(Integer, primary_key=True)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    post_id = Column(Integer, ForeignKey('posts.id'), nullable=False)
    
    # 关系定义
    author = relationship("User", back_populates="comments")
    post = relationship("Post", back_populates="comments")
    
    def __repr__(self):
        return f"<Comment(content='{self.content[:20]}...')>"

# 数据库连接和会话设置
engine = create_engine('sqlite:///blog.db', echo=True)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
```

#### 基本CRUD操作
```python
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import joinedload

# 创建会话
session = Session()

try:
    # 创建(Create)
    new_user = User(
        username='alice',
        email='alice@example.com',
        password_hash='hashed_password_here'
    )
    session.add(new_user)
    session.commit()
    
    # 批量创建
    users = [
        User(username='bob', email='bob@example.com', password_hash='hash1'),
        User(username='charlie', email='charlie@example.com', password_hash='hash2')
    ]
    session.add_all(users)
    session.commit()
    
    # 读取(Read)
    # 查询所有用户
    all_users = session.query(User).all()
    
    # 按ID查询
    user = session.query(User).get(1)
    
    # 条件查询
    alice = session.query(User).filter(User.username == 'alice').first()
    
    # 复杂条件查询
    users = session.query(User).filter(
        User.username.like('%al%')
    ).filter(
        User.created_at > datetime(2023, 1, 1)
    ).all()
    
    # 排序和限制
    recent_users = session.query(User).order_by(User.created_at.desc()).limit(10).all()
    
    # 聚合查询
    user_count = session.query(User).count()
    avg_age = session.query(func.avg(User.age)).scalar()
    
    # 更新(Update)
    user = session.query(User).filter(User.username == 'alice').first()
    if user:
        user.email = 'alice_new@example.com'
        session.commit()
    
    # 批量更新
    session.query(User).filter(User.username.like('temp_%')).update({
        User.email: 'updated@example.com'
    })
    session.commit()
    
    # 删除(Delete)
    user = session.query(User).filter(User.username == 'bob').first()
    if user:
        session.delete(user)
        session.commit()
    
    # 批量删除
    session.query(User).filter(User.username.like('spam_%')).delete()
    session.commit()
    
except IntegrityError as e:
    session.rollback()
    print(f"数据完整性错误: {e}")
except Exception as e:
    session.rollback()
    print(f"操作失败: {e}")
finally:
    session.close()
```

#### 关系操作
```python
from sqlalchemy.orm import joinedload, subqueryload

# 创建关联数据
session = Session()

try:
    # 创建用户
    user = User(username='david', email='david@example.com', password_hash='hash')
    session.add(user)
    session.flush()  # 获取ID但不提交事务
    
    # 创建文章并与用户关联
    post = Post(
        title='我的第一篇文章',
        content='这是文章内容...',
        author=user  # 直接关联对象
    )
    session.add(post)
    session.commit()
    
    # 或者通过外键关联
    another_post = Post(
        title='另一篇文章',
        content='更多内容...',
        user_id=user.id  # 使用外键
    )
    session.add(another_post)
    session.commit()
    
    # 创建评论
    comment = Comment(
        content='很好的文章!',
        author=user,
        post=post
    )
    session.add(comment)
    session.commit()
    
    # 查询关联数据
    # N+1问题演示（不推荐）
    posts = session.query(Post).all()
    for post in posts:
        print(f"文章: {post.title}, 作者: {post.author.username}")  # 每次都会查询作者
    
    # 使用joinedload避免N+1问题
    posts = session.query(Post).options(joinedload(Post.author)).all()
    for post in posts:
        print(f"文章: {post.title}, 作者: {post.author.username}")
    
    # 查询带评论的文章
    posts = session.query(Post).options(
        joinedload(Post.author),
        subqueryload(Post.comments).joinedload(Comment.author)
    ).all()
    
    for post in posts:
        print(f"文章: {post.title} by {post.author.username}")
        for comment in post.comments:
            print(f"  评论: {comment.content} by {comment.author.username}")
    
except Exception as e:
    session.rollback()
    print(f"操作失败: {e}")
finally:
    session.close()
```

### 4. Django ORM详解

#### 模型定义
```python
# models.py
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone

# 自定义用户模型
class User(AbstractUser):
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True)
    birth_date = models.DateField(null=True, blank=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

# 文章模型
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=False)
    tags = models.ManyToManyField('Tag', blank=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['author', '-created_at']),
        ]
    
    def __str__(self):
        return self.title

# 标签模型
class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.name

# 评论模型
class Comment(models.Model):
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    created_at = models.DateTimeField(default=timezone.now)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f'Comment by {self.author.username} on {self.post.title}'
```

#### Django ORM查询
```python
from django.db.models import Q, Count, Avg, F
from django.utils import timezone
from datetime import timedelta

# 基本查询
# 获取所有文章
posts = Post.objects.all()

# 获取特定文章
post = Post.objects.get(id=1)

# 过滤查询
published_posts = Post.objects.filter(published=True)
recent_posts = Post.objects.filter(
    created_at__gte=timezone.now() - timedelta(days=7)
)

# 复杂查询
# Q对象用于复杂查询条件
posts = Post.objects.filter(
    Q(title__icontains='django') | Q(content__icontains='django')
).filter(
    published=True
).exclude(
    author__username='spam_user'
)

# 关联查询
# 正向外键查询
user_posts = Post.objects.filter(author__username='alice')

# 反向外键查询
user = User.objects.get(username='alice')
posts = user.posts.all()  # related_name='posts'

# 多对多查询
tag = Tag.objects.get(name='python')
tagged_posts = tag.post_set.all()  # 默认反向关系名

# ManyToMany关系也可以直接查询
python_posts = Post.objects.filter(tags__name='python')

# 聚合查询
from django.db.models import Count, Avg, Sum

# 统计每个用户的帖子数量
user_post_counts = User.objects.annotate(
    post_count=Count('posts')
).filter(post_count__gt=0)

# 计算平均每篇文章的评论数
posts_with_avg_comments = Post.objects.annotate(
    comment_count=Count('comments')
).aggregate(
    avg_comments=Avg('comment_count')
)

# 优化查询
# select_related - 用于外键关系，JOIN查询
posts = Post.objects.select_related('author').all()

# prefetch_related - 用于多对多和反向外键，额外查询
posts = Post.objects.prefetch_related('tags', 'comments').all()

# 使用F表达式进行字段间比较
Post.objects.filter(updated_at__gt=F('created_at') + timedelta(hours=1))
```

### 5. Peewee ORM详解

#### 模型定义和基本操作
```python
from peewee import *
from datetime import datetime

# 创建数据库连接
db = SqliteDatabase('blog.db')

# 基础模型类
class BaseModel(Model):
    class Meta:
        database = db

# 用户模型
class User(BaseModel):
    username = CharField(unique=True)
    email = CharField(unique=True)
    password_hash = CharField()
    created_at = DateTimeField(default=datetime.now)
    is_active = BooleanField(default=True)
    
    def __str__(self):
        return self.username

# 文章模型
class Post(BaseModel):
    title = CharField()
    content = TextField()
    author = ForeignKeyField(User, backref='posts')
    created_at = DateTimeField(default=datetime.now)
    published = BooleanField(default=False)
    
    class Meta:
        indexes = (
            (('title',), False),  # 非唯一索引
            (('author', 'created_at'), False),
        )
    
    def __str__(self):
        return self.title

# 创建表
db.connect()
db.create_tables([User, Post])

# 基本CRUD操作
# 创建
user = User.create(
    username='alice',
    email='alice@example.com',
    password_hash='hashed_password'
)

# 批量创建
users = [
    {'username': 'bob', 'email': 'bob@example.com', 'password_hash': 'hash1'},
    {'username': 'charlie', 'email': 'charlie@example.com', 'password_hash': 'hash2'}
]
User.insert_many(users).execute()

# 查询
# 获取所有用户
all_users = User.select()

# 条件查询
alice = User.get(User.username == 'alice')
active_users = User.select().where(User.is_active == True)

# 排序和限制
recent_users = User.select().order_by(User.created_at.desc()).limit(10)

# 更新
query = User.update({User.email: 'newemail@example.com'}).where(User.username == 'alice')
updated_rows = query.execute()

# 删除
query = User.delete().where(User.username == 'bob')
deleted_rows = query.execute()

# 关系查询
# 创建文章
post = Post.create(
    title='我的第一篇文章',
    content='文章内容...',
    author=user
)

# 查询用户及其文章
user_with_posts = User.select().join(Post).where(User.username == 'alice')
for user in user_with_posts:
    print(f"用户: {user.username}")
    for post in user.posts:
        print(f"  文章: {post.title}")

# 使用prefetch优化关系查询
users_with_posts = User.select().prefetch(Post)
for user in users_with_posts:
    print(f"用户: {user.username} 有 {len(user.posts)} 篇文章")
```

### 6. 异步ORM (Tortoise ORM)

#### 模型定义和操作
```python
from tortoise.models import Model
from tortoise import fields
from tortoise.transactions import in_transaction
from datetime import datetime

# 用户模型
class User(Model):
    id = fields.IntField(pk=True)
    username = fields.CharField(max_length=80, unique=True)
    email = fields.CharField(max_length=120, unique=True)
    password_hash = fields.CharField(max_length=128)
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)
    is_active = fields.BooleanField(default=True)
    
    # 关系
    posts: fields.ReverseRelation["Post"]
    
    def __str__(self):
        return self.username
    
    class Meta:
        table = "users"

# 文章模型
class Post(Model):
    id = fields.IntField(pk=True)
    title = fields.CharField(max_length=200)
    content = fields.TextField()
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)
    published = fields.BooleanField(default=False)
    
    # 外键关系
    author: fields.ForeignKeyRelation[User] = fields.ForeignKeyField(
        'models.User', related_name='posts'
    )
    
    # 多对多关系
    tags: fields.ManyToManyRelation["Tag"]
    
    def __str__(self):
        return self.title
    
    class Meta:
        table = "posts"

# 标签模型
class Tag(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=50, unique=True)
    created_at = fields.DatetimeField(auto_now_add=True)
    
    # 多对多关系反向引用
    posts: fields.ManyToManyRelation[Post]
    
    def __str__(self):
        return self.name
    
    class Meta:
        table = "tags"

# 数据库配置
from tortoise import Tortoise

async def init():
    await Tortoise.init(
        db_url='sqlite://blog.db',
        modules={'models': ['__main__']}  # 指向包含模型的模块
    )
    await Tortoise.generate_schemas()

# 异步CRUD操作
async def crud_operations():
    # 创建
    user = await User.create(
        username='alice',
        email='alice@example.com',
        password_hash='hashed_password'
    )
    
    # 批量创建
    users_data = [
        {'username': 'bob', 'email': 'bob@example.com', 'password_hash': 'hash1'},
        {'username': 'charlie', 'email': 'charlie@example.com', 'password_hash': 'hash2'}
    ]
    users = await User.bulk_create([User(**data) for data in users_data])
    
    # 查询
    # 获取所有用户
    all_users = await User.all()
    
    # 条件查询
    alice = await User.get(username='alice')
    
    # 过滤查询
    active_users = await User.filter(is_active=True)
    
    # 复杂查询
    recent_active_users = await User.filter(
        is_active=True,
        created_at__gte=datetime(2023, 1, 1)
    ).order_by('-created_at').limit(10)
    
    # 更新
    await User.filter(username='alice').update(email='alice_new@example.com')
    
    # 删除
    await User.filter(username='bob').delete()
    
    # 关系操作
    post = await Post.create(
        title='我的第一篇文章',
        content='文章内容...',
        author=user
    )
    
    # 添加多对多关系
    tag_python = await Tag.create(name='python')
    await post.tags.add(tag_python)
    
    # 查询关联数据
    posts = await Post.all().prefetch_related('author', 'tags')
    for post in posts:
        print(f"文章: {post.title} by {post.author.username}")
        for tag in post.tags:
            print(f"  标签: {tag.name}")

# 事务操作
async def transaction_example():
    async with in_transaction() as connection:
        user = await User.create(
            username='david',
            email='david@example.com',
            password_hash='hash',
            using_db=connection
        )
        
        post = await Post.create(
            title='事务中的文章',
            content='内容...',
            author=user,
            using_db=connection
        )
        
        # 如果这里出现异常，整个事务会回滚
        # raise Exception("模拟错误")
```

## 常见面试问题

### 1. SQLAlchemy中的lazy和eager加载有什么区别？
答：
- **Lazy Loading（懒加载）**：只有在访问关系属性时才执行查询
- **Eager Loading（饥渴加载）**：在主查询时就加载相关数据

```python
from sqlalchemy.orm import lazyload, joinedload, subqueryload

# Lazy Loading (默认行为)
user = session.query(User).first()
# 这时还没有查询posts
for post in user.posts:  # 访问posts时才查询
    print(post.title)

# Eager Loading - joinedload (使用JOIN)
user = session.query(User).options(joinedload(User.posts)).first()
# posts已经在上面的查询中加载了

# Eager Loading - subqueryload (使用子查询)
user = session.query(User).options(subqueryload(User.posts)).first()
# posts通过额外的查询加载

# Eager Loading - selectinload (使用IN查询，SQLAlchemy 1.2+)
from sqlalchemy.orm import selectinload
user = session.query(User).options(selectinload(User.posts)).first()

# 性能对比示例
# N+1问题 (Lazy Loading)
users = session.query(User).all()
for user in users:
    print(f"用户: {user.username}")
    for post in user.posts:  # 每个用户都会执行一次查询
        print(f"  文章: {post.title}")

# 解决N+1问题 (Eager Loading)
users = session.query(User).options(joinedload(User.posts)).all()
for user in users:
    print(f"用户: {user.username}")
    for post in user.posts:  # 不会产生额外查询
        print(f"  文章: {post.title}")
```

### 2. Django ORM中的select_related和prefetch_related有什么区别？
答：
- **select_related**：适用于外键和一对一关系，使用JOIN查询
- **prefetch_related**：适用于多对多和反向外键关系，使用额外查询

```python
# models.py
class Author(models.Model):
    name = models.CharField(max_length=100)

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    tags = models.ManyToManyField('Tag')

class Tag(models.Model):
    name = models.CharField(max_length=50)

# select_related示例 - 外键关系
# 不好的做法 (N+1查询)
books = Book.objects.all()
for book in books:
    print(f"{book.title} by {book.author.name}")  # 每本书都会查询作者

# 好的做法 (使用JOIN)
books = Book.objects.select_related('author').all()
for book in books:
    print(f"{book.title} by {book.author.name}")  # 只有一次查询

# prefetch_related示例 - 多对多关系
# 不好的做法 (N+1查询)
books = Book.objects.all()
for book in books:
    print(f"{book.title} tags: {[tag.name for tag in book.tags.all()]}")  # 每本书都会查询标签

# 好的做法 (额外查询)
books = Book.objects.prefetch_related('tags').all()
for book in books:
    print(f"{book.title} tags: {[tag.name for tag in book.tags.all()]}")  # 只有两次查询

# 组合使用
books = Book.objects.select_related('author').prefetch_related('tags').all()
```

### 3. ORM中的n+1查询问题是什么？如何解决？
答：N+1查询问题是当查询主对象后，在遍历关联对象时产生的性能问题。

```python
# 问题演示 (以SQLAlchemy为例)
# 假设有100个用户，每个用户有5篇文章

# 错误的做法 - N+1查询
users = session.query(User).all()  # 1次查询获取所有用户
for user in users:
    print(f"用户: {user.username}")
    for post in user.posts:  # 每个用户执行1次查询，总共101次查询
        print(f"  文章: {post.title}")

# 解决方案1: 使用joinedload
users = session.query(User).options(joinedload(User.posts)).all()  # 1次JOIN查询
for user in users:
    print(f"用户: {user.username}")
    for post in user.posts:  # 无额外查询
        print(f"  文章: {post.title}")

# 解决方案2: 使用subqueryload
users = session.query(User).options(subqueryload(User.posts)).all()  # 2次查询
for user in users:
    print(f"用户: {user.username}")
    for post in user.posts:  # 无额外查询
        print(f"  文章: {post.title}")

# 在Django中解决N+1问题
# 错误做法
posts = Post.objects.all()
for post in posts:
    print(f"{post.title} by {post.author.username}")  # 每篇文章查询一次作者

# 正确做法
posts = Post.objects.select_related('author').all()  # JOIN查询
for post in posts:
    print(f"{post.title} by {post.author.username}")  # 无额外查询
```

### 4. SQLAlchemy中的relationship参数有哪些重要选项？
答：relationship的重要参数包括：

```python
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    
    # 基本关系
    posts = relationship("Post")
    
    # 指定外键
    addresses = relationship("Address", foreign_keys="Address.user_id")
    
    # 反向关系
    orders = relationship("Order", back_populates="customer")
    
    # 级联操作
    documents = relationship("Document", cascade="all, delete-orphan")
    
    # 懒加载选项
    profiles = relationship("Profile", lazy="select")      # 默认，懒加载
    settings = relationship("Setting", lazy="joined")      # 饥渴加载
    logs = relationship("Log", lazy="subquery")           # 子查询加载
    
    # 排序
    comments = relationship("Comment", order_by="Comment.created_at")
    
    # 主要关系
    primary_address = relationship(
        "Address",
        primaryjoin="and_(User.id==Address.user_id, Address.is_primary==True)",
        uselist=False
    )

class Post(Base):
    __tablename__ = 'posts'
    id = Column(Integer, primary_key=True)
    title = Column(String(100))
    user_id = Column(Integer, ForeignKey('users.id'))
    
    # 反向关系
    author = relationship("User", back_populates="orders")
    
    # 一对一关系
    metadata = relationship("PostMetadata", uselist=False, cascade="all, delete-orphan")
    
    # 多对多关系
    tags = relationship(
        "Tag",
        secondary="post_tags",  # 关联表
        back_populates="posts"
    )

# 关联表定义
from sqlalchemy import Table

post_tags = Table(
    'post_tags',
    Base.metadata,
    Column('post_id', Integer, ForeignKey('posts.id')),
    Column('tag_id', Integer, ForeignKey('tags.id'))
)

class Tag(Base):
    __tablename__ = 'tags'
    id = Column(Integer, primary_key=True)
    name = Column(String(50))
    
    # 多对多反向关系
    posts = relationship("Post", secondary=post_tags, back_populates="tags")
```

### 5. Django ORM中的related_name和related_query_name有什么区别？
答：
- **related_name**：定义反向关系的属性名
- **related_query_name**：定义反向关系查询时使用的名称

```python
# models.py
class Author(models.Model):
    name = models.CharField(max_length=100)

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name='books',           # 反向访问属性名
        related_query_name='book'       # 反向查询名称
    )

# 使用示例
# related_name的使用
author = Author.objects.get(name='鲁迅')
books = author.books.all()  # 使用related_name访问作者的所有书籍

# related_query_name的使用
# 在查询中使用
authors = Author.objects.filter(book__title__icontains='朝花夕拾')
# 等价于
authors = Author.objects.filter(books__title__icontains='朝花夕拾')

# 如果不指定related_name，默认使用模型名的小写加_set
class Article(models.Model):
    title = models.CharField(max_length=200)
    writer = models.ForeignKey(Author, on_delete=models.CASCADE)
    # 默认反向关系名为 article_set

author = Author.objects.get(name='鲁迅')
articles = author.article_set.all()  # 默认反向关系名
```

## 最佳实践

### 1. SQLAlchemy最佳实践

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from sqlalchemy.pool import QueuePool
from contextlib import contextmanager
import logging

# 1. 数据库连接池配置
engine = create_engine(
    'postgresql://user:password@localhost/dbname',
    poolclass=QueuePool,        # 使用队列池
    pool_size=10,               # 连接池大小
    max_overflow=20,            # 超出pool_size后最多创建的连接数
    pool_timeout=30,            # 获取连接的超时时间
    pool_recycle=3600,          # 连接回收时间(秒)
    pool_pre_ping=True,         # 连接前测试
    echo=False                  # 生产环境设为False
)

# 2. 会话管理
SessionLocal = scoped_session(sessionmaker(bind=engine))

# 3. 上下文管理器确保会话正确关闭
@contextmanager
def get_db_session():
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception as e:
        session.rollback()
        logging.error(f"数据库操作失败: {e}")
        raise
    finally:
        session.close()

# 4. 基础CRUD混入类
class CRUDMixin:
    @classmethod
    def create(cls, **kwargs):
        with get_db_session() as session:
            instance = cls(**kwargs)
            session.add(instance)
            return instance
    
    @classmethod
    def get(cls, id):
        with get_db_session() as session:
            return session.query(cls).get(id)
    
    @classmethod
    def filter(cls, **kwargs):
        with get_db_session() as session:
            return session.query(cls).filter_by(**kwargs).all()
    
    def update(self, **kwargs):
        with get_db_session() as session:
            for key, value in kwargs.items():
                setattr(self, key, value)
            session.merge(self)
            return self
    
    def delete(self):
        with get_db_session() as session:
            session.delete(self)

# 5. 模型继承最佳实践
class TimestampMixin:
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Base(TimestampMixin, CRUDMixin):
    __abstract__ = True
    id = Column(Integer, primary_key=True)

# 6. 查询优化
class UserRepository:
    @staticmethod
    def get_user_with_posts(user_id):
        """获取用户及其文章，优化查询"""
        with get_db_session() as session:
            return session.query(User)\
                         .options(joinedload(User.posts))\
                         .get(user_id)
    
    @staticmethod
    def get_recent_active_users(limit=10):
        """获取最近活跃用户"""
        with get_db_session() as session:
            return session.query(User)\
                         .filter(User.is_active == True)\
                         .order_by(User.last_login.desc())\
                         .limit(limit)\
                         .all()
```

### 2. Django ORM最佳实践

```python
# 1. 模型设计最佳实践
from django.db import models
from django.contrib.auth.models import AbstractUser

class TimeStampedModel(models.Model):
    """时间戳基类"""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        abstract = True
        ordering = ['-created_at']

class User(AbstractUser, TimeStampedModel):
    """自定义用户模型"""
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

class Post(TimeStampedModel):
    """文章模型"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    content = models.TextField()
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='posts'
    )
    published = models.BooleanField(default=False)
    tags = models.ManyToManyField('Tag', blank=True)
    
    class Meta(TimeStampedModel.Meta):
        indexes = [
            models.Index(fields=['published', '-created_at']),
            models.Index(fields=['author', '-created_at']),
        ]
    
    def __str__(self):
        return self.title

# 2. 查询优化最佳实践
class PostQuerySet(models.QuerySet):
    def published(self):
        return self.filter(published=True)
    
    def by_author(self, author):
        return self.filter(author=author)
    
    def with_author(self):
        return self.select_related('author')
    
    def with_tags(self):
        return self.prefetch_related('tags')

class PostManager(models.Manager):
    def get_queryset(self):
        return PostQuerySet(self.model, using=self._db)
    
    def published(self):
        return self.get_queryset().published()
    
    def by_author(self, author):
        return self.get_queryset().by_author(author)

class Post(models.Model):
    # ... 字段定义 ...
    
    objects = PostManager()

# 使用示例
published_posts = Post.objects.published()
author_posts = Post.objects.by_author(user).with_author()

# 3. 数据库迁移最佳实践
# migrations/0001_initial.py
"""
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    
    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
    ]
    
    operations = [
        migrations.CreateModel(
            name='User',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('password', models.CharField(max_length=128, verbose_name='password')),
                ('last_login', models.DateTimeField(blank=True, null=True, verbose_name='last login')),
                ('is_superuser', models.BooleanField(default=False, help_text='Designates that this user has all permissions without explicitly assigning them.', verbose_name='superuser status')),
                ('username', models.CharField(error_messages={'unique': 'A user with that username already exists.'}, help_text='Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.', max_length=150, unique=True, verbose_name='username')),
                ('first_name', models.CharField(blank=True, max_length=150, verbose_name='first name')),
                ('last_name', models.CharField(blank=True, max_length=150, verbose_name='last name')),
                ('email', models.EmailField(max_length=254, unique=True)),
                ('bio', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('is_active', models.BooleanField(default=True)),
                ('groups', models.ManyToManyField(blank=True, help_text='The groups this user belongs to. A user will get all permissions granted to each of their groups.', related_name='user_set', related_query_name='user', to='auth.Group', verbose_name='groups')),
                ('user_permissions', models.ManyToManyField(blank=True, help_text='Specific permissions for this user.', related_name='user_set', related_query_name='user', to='auth.Permission', verbose_name='user permissions')),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
    ]
"""

# 4. 性能优化技巧
# 使用explain()分析查询
queryset = Post.objects.filter(published=True).select_related('author')
print(queryset.explain())  # 查看SQL执行计划

# 使用only()和defer()优化字段选择
posts = Post.objects.only('title', 'created_at')  # 只获取指定字段
posts = Post.objects.defer('content')  # 排除大字段

# 使用iterator()处理大数据集
for post in Post.objects.iterator(chunk_size=1000):
    # 处理单个对象，避免大量数据载入内存
    process_post(post)
```

### 3. 安全最佳实践

```python
# 1. 防止SQL注入
# 错误做法
def unsafe_query(username):
    # 危险！直接拼接用户输入
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return execute_raw_sql(query)

# 正确做法
def safe_query(username):
    # 使用参数化查询
    return User.objects.filter(username=username)

# 2. 数据验证和清理
from django.core.exceptions import ValidationError
import re

class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    
    def clean(self):
        # 自定义验证
        if self.username and not re.match(r'^[a-zA-Z0-9_]+$', self.username):
            raise ValidationError('用户名只能包含字母、数字和下划线')
        
        # 检查用户名是否为保留词
        reserved_names = ['admin', 'root', 'administrator']
        if self.username.lower() in reserved_names:
            raise ValidationError('该用户名不可用')
    
    def save(self, *args, **kwargs):
        # 保存前清理数据
        if self.username:
            self.username = self.username.strip().lower()
        super().save(*args, **kwargs)

# 3. 敏感数据处理
from cryptography.fernet import Fernet
import os

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20)
    id_card_number = models.CharField(max_length=18)
    
    # 加密存储敏感信息
    def encrypt_sensitive_data(self):
        key = os.environ.get('ENCRYPTION_KEY')
        if not key:
            key = Fernet.generate_key()
            print(f"请保存此密钥: {key.decode()}")
        
        cipher_suite = Fernet(key)
        self.id_card_number = cipher_suite.encrypt(
            self.id_card_number.encode()
        ).decode()
    
    def decrypt_sensitive_data(self):
        key = os.environ.get('ENCRYPTION_KEY')
        if key:
            cipher_suite = Fernet(key)
            return cipher_suite.decrypt(
                self.id_card_number.encode()
            ).decode()
        return self.id_card_number
```

## 快速入门提示

1. **选择合适的ORM**：
   ```python
   # SQLAlchemy - 功能全面，适合复杂应用
   pip install sqlalchemy
   
   # Django ORM - Django项目首选
   pip install django
   
   # Peewee - 轻量级，适合小型项目
   pip install peewee
   
   # Tortoise ORM - 异步应用首选
   pip install tortoise-orm
   ```

2. **学习路径**：
   ```python
   # 第一步：掌握基本CRUD操作
   # SQLAlchemy
   user = User(username='alice', email='alice@example.com')
   session.add(user)
   session.commit()
   
   # Django ORM
   user = User.objects.create(username='alice', email='alice@example.com')
   
   # 第二步：学习关系操作
   # SQLAlchemy
   posts = session.query(Post).options(joinedload(Post.author)).all()
   
   # Django ORM
   posts = Post.objects.select_related('author').all()
   
   # 第三步：掌握查询优化
   # 使用适当的加载策略避免N+1问题
   
   # 第四步：学习迁移和部署
   # Django: python manage.py makemigrations && python manage.py migrate
   # SQLAlchemy: 使用Alembic
   ```

3. **实践项目建议**：
   - 博客系统
   - 电商平台
   - 社交网络应用
   - 内容管理系统

4. **推荐资源**：
   - SQLAlchemy官方文档
   - Django官方文档
   - 《Essential SQLAlchemy》
   - 《Two Scoops of Django》
   - 各ORM的GitHub仓库和示例项目