# Django框架详解

## 核心概念速查

### 1. Django框架概述
- **全称**：Django
- **类型**：高级Python Web框架
- **设计理念**：DRY（Don't Repeat Yourself）和"约定优于配置"
- **架构模式**：MTV（Model-Template-View）模式，类似于MVC
- **官方网站**：[https://www.djangoproject.com/](https://www.djangoproject.com/)

### 2. Django的主要特性
- **ORM（对象关系映射）**：允许使用Python代码而不是SQL来操作数据库
- **管理界面**：自动生成强大的管理后台
- **URL路由**：优雅的URL设计
- **模板系统**：强大且可扩展的模板引擎
- **表单处理**：简化HTML表单的创建、验证和处理
- **用户认证**：内置用户认证和权限系统
- **缓存系统**：支持多种缓存后端
- **国际化**：支持多语言应用开发
- **安全性**：内置防护多种Web攻击手段

### 3. Django项目结构
```bash
# 创建Django项目
django-admin startproject myproject
cd myproject

# 项目结构
myproject/
    manage.py               # Django项目的命令行工具
    myproject/              # 项目配置目录
        __init__.py         # Python包标识文件
        settings.py         # 项目配置文件
        urls.py             # 项目级别的URL配置
        wsgi.py             # WSGI兼容的Web服务器入口
        asgi.py             # ASGI兼容的异步Web服务器入口
    myapp/                  # 应用目录（需要手动创建）
        migrations/         # 数据库迁移文件
        __init__.py
        admin.py            # 应用的管理后台配置
        apps.py             # 应用配置
        models.py           # 数据模型
        tests.py            # 测试代码
        views.py            # 视图函数
        urls.py             # 应用级别的URL配置
```

### 4. Django核心组件详解

#### Models（模型）
```python
# models.py
from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = '文章'
        verbose_name_plural = '文章'
    
    def __str__(self):
        return self.title

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name = '分类'
        verbose_name_plural = '分类'
    
    def __str__(self):
        return self.name
```

#### Views（视图）
```python
# views.py
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.core.paginator import Paginator
from .models import Post, Category

# 函数式视图
def post_list(request):
    posts = Post.objects.filter(published=True)
    paginator = Paginator(posts, 5)  # 每页显示5篇文章
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'posts/list.html', {'page_obj': page_obj})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk, published=True)
    return render(request, 'posts/detail.html', {'post': post})

# 类视图
from django.views.generic import ListView, DetailView

class PostListView(ListView):
    model = Post
    template_name = 'posts/list.html'
    context_object_name = 'posts'
    paginate_by = 5
    
    def get_queryset(self):
        return Post.objects.filter(published=True)

class PostDetailView(DetailView):
    model = Post
    template_name = 'posts/detail.html'
    context_object_name = 'post'
```

#### Templates（模板）
```html
<!-- templates/posts/list.html -->
<!DOCTYPE html>
<html>
<head>
    <title>博客文章列表</title>
</head>
<body>
    <h1>博客文章</h1>
    {% for post in page_obj %}
        <div class="post">
            <h2><a href="{% url 'post_detail' post.pk %}">{{ post.title }}</a></h2>
            <p>{{ post.content|truncatewords:30 }}</p>
            <small>作者: {{ post.author }} | 发布时间: {{ post.created_at }}</small>
        </div>
    {% empty %}
        <p>暂无文章。</p>
    {% endfor %}
    
    <!-- 分页 -->
    {% if page_obj.has_other_pages %}
        <div class="pagination">
            <span class="page-links">
                {% if page_obj.has_previous %}
                    <a href="?page=1">&laquo; 首页</a>
                    <a href="?page={{ page_obj.previous_page_number }}">上一页</a>
                {% endif %}
                
                <span class="current">
                    第 {{ page_obj.number }} 页，共 {{ page_obj.paginator.num_pages }} 页
                </span>
                
                {% if page_obj.has_next %}
                    <a href="?page={{ page_obj.next_page_number }}">下一页</a>
                    <a href="?page={{ page_obj.paginator.num_pages }}">末页 &raquo;</a>
                {% endif %}
            </span>
        </div>
    {% endif %}
</body>
</html>
```

#### URLs（路由）
```python
# myproject/urls.py (项目级)
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('posts/', include('myapp.urls')),
    path('', include('myapp.urls')),
]

# myapp/urls.py (应用级)
from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    # 类视图的URL配置
    # path('', views.PostListView.as_view(), name='post_list'),
    # path('post/<int:pk>/', views.PostDetailView.as_view(), name='post_detail'),
]
```

#### Forms（表单）
```python
# forms.py
from django import forms
from .models import Post, Category

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'published']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10}),
            'published': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control'}))
    subject = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control'}))
    message = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5}))
```

## 常见面试问题

### 1. Django的 MTV 模式是什么？
答：MTV模式是Django特有的软件架构模式：
- **M (Model)**：负责数据存取，与数据库交互
- **T (Template)**：负责如何展示数据给用户
- **V (View)**：负责业务逻辑，处理用户请求并返回响应

这与传统的MVC模式相对应：
- M 对应 Model
- T 对应 View
- V 对应 Controller

### 2. Django中如何处理用户认证？
答：Django提供了内置的认证系统：
```python
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin

# 用户登录
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': '用户名或密码错误'})
    return render(request, 'login.html')

# 要求用户登录的装饰器
@login_required
def protected_view(request):
    return render(request, 'protected.html')

# 类视图中使用LoginRequiredMixin
class ProtectedView(LoginRequiredMixin, TemplateView):
    template_name = 'protected.html'
    login_url = '/login/'
```

### 3. Django ORM的常用查询方法有哪些？
答：Django ORM提供了丰富的查询API：
```python
# 基本查询
Post.objects.all()                          # 查询所有记录
Post.objects.get(pk=1)                      # 根据主键获取单条记录
Post.objects.filter(title__contains='Django')  # 条件查询
Post.objects.exclude(published=False)       # 排除查询

# 字段查询
Post.objects.filter(created_at__year=2023)  # 日期查询
Post.objects.filter(title__icontains='python')  # 大小写不敏感包含查询

# 关联查询
Post.objects.select_related('author')       # JOIN查询外键
Post.objects.prefetch_related('tags')       # 预加载多对多关系

# 聚合查询
from django.db.models import Count, Avg, Sum
Post.objects.aggregate(Count('id'))         # 聚合统计
Post.objects.values('author').annotate(count=Count('id'))  # 分组统计

# 链式查询
Post.objects.filter(published=True).order_by('-created_at')[:10]
```

### 4. Django中如何处理静态文件？
答：Django通过STATIC_URL和STATICFILES_DIRS设置处理静态文件：
```python
# settings.py
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    BASE_DIR / "static",
]
STATIC_ROOT = BASE_DIR / "staticfiles"  # 生产环境中收集静态文件的目录

# 模板中使用静态文件
# {% load static %}
# <link rel="stylesheet" type="text/css" href="{% static 'css/style.css' %}">
```

### 5. Django中如何实现缓存？
答：Django支持多种缓存后端：
```python
# settings.py
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}

# 视图中使用缓存
from django.views.decorators.cache import cache_page
from django.core.cache import cache

@cache_page(60 * 15)  # 缓存15分钟
def my_view(request):
    return render(request, 'my_template.html')

# 在代码中使用缓存
def get_data():
    data = cache.get('my_data')
    if data is None:
        data = expensive_function()
        cache.set('my_data', data, 60*15)  # 缓存15分钟
    return data
```

## 最佳实践

### 1. 项目结构优化
```python
# 推荐的Django项目结构
myproject/
    apps/                   # 所有应用集中存放
        __init__.py
        accounts/           # 用户相关功能
        blog/               # 博客功能
        shop/               # 商城功能
    config/                 # 配置文件
        settings/
            __init__.py
            base.py         # 基础配置
            development.py  # 开发环境配置
            production.py   # 生产环境配置
        urls.py
        wsgi.py
    static/                 # 静态文件
    templates/              # 模板文件
    requirements/
        base.txt
        development.txt
        production.txt
    manage.py
```

### 2. 模型设计最佳实践
```python
# models.py
from django.db import models
from django.urls import reverse

class TimeStampedModel(models.Model):
    """时间戳抽象基类"""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        abstract = True

class Post(TimeStampedModel):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    content = models.TextField()
    author = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    status = models.CharField(
        max_length=10,
        choices=[('draft', '草稿'), ('published', '已发布')],
        default='draft'
    )
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
        ]
    
    def get_absolute_url(self):
        return reverse('post_detail', kwargs={'slug': self.slug})
    
    def __str__(self):
        return self.title
```

### 3. 安全性最佳实践
```python
# settings.py 安全配置
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# 自定义中间件增强安全性
class SecurityMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        response = self.get_response(request)
        response['X-Content-Type-Options'] = 'nosniff'
        response['X-Frame-Options'] = 'DENY'
        return response
```

### 4. 性能优化技巧
```python
# 使用select_related和prefetch_related减少数据库查询
# bad
posts = Post.objects.all()
for post in posts:
    print(post.author.username)  # N+1查询问题

# good
posts = Post.objects.select_related('author').all()
for post in posts:
    print(post.author.username)  # 只有一次查询

# 使用数据库索引
class Post(models.Model):
    title = models.CharField(max_length=200, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['-created_at', 'title']),
        ]

# 使用缓存避免重复计算
from django.core.cache import cache

def expensive_calculation():
    result = cache.get('expensive_result')
    if result is None:
        result = perform_expensive_operation()
        cache.set('expensive_result', result, 3600)  # 缓存1小时
    return result
```

## 快速入门提示

1. **环境搭建**：
   ```bash
   pip install django
   django-admin startproject myproject
   cd myproject
   python manage.py runserver
   ```

2. **创建应用**：
   ```bash
   python manage.py startapp myapp
   # 在settings.py中注册应用
   INSTALLED_APPS = [
       ...
       'myapp',
   ]
   ```

3. **数据库迁移**：
   ```bash
   python manage.py makemigrations  # 创建迁移文件
   python manage.py migrate         # 执行迁移
   ```

4. **创建超级用户**：
   ```bash
   python manage.py createsuperuser
   ```

5. **常用命令**：
   ```bash
   python manage.py runserver       # 启动开发服务器
   python manage.py shell           # 进入Django shell
   python manage.py collectstatic   # 收集静态文件
   python manage.py test            # 运行测试
   ```

6. **学习路线**：
   - 熟悉Django MTV架构
   - 学习模型定义和ORM查询
   - 掌握模板系统和表单处理
   - 理解用户认证和权限系统
   - 学习Django Admin的使用
   - 实践部署Django应用