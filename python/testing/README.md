# Python测试知识点

## 核心概念速查

### 1. Python测试概述
- **定义**：测试是验证代码是否按预期工作的过程
- **目的**：
  - 确保代码正确性
  - 防止回归错误
  - 提高代码质量
  - 增强开发信心
- **测试类型**：
  - **单元测试**：测试单个函数或类
  - **集成测试**：测试组件间的交互
  - **端到端测试**：测试完整用户流程
  - **性能测试**：测试系统性能指标

### 2. 测试框架概览
- **unittest**：Python标准库中的测试框架，类似JUnit
- **pytest**：功能强大且简洁的第三方测试框架
- **nose/nose2**：unittest的扩展，现已不再积极维护
- **doctest**：从文档字符串中提取测试用例

### 3. unittest基础
```python
import unittest
from unittest.mock import patch, MagicMock

# 被测试的代码
class Calculator:
    def add(self, a, b):
        return a + b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    def fetch_data(self, url):
        # 模拟网络请求
        import requests
        response = requests.get(url)
        return response.json()

# 测试类
class TestCalculator(unittest.TestCase):
    def setUp(self):
        """每个测试方法执行前调用"""
        self.calc = Calculator()
    
    def tearDown(self):
        """每个测试方法执行后调用"""
        pass
    
    def test_add(self):
        """测试加法"""
        result = self.calc.add(2, 3)
        self.assertEqual(result, 5)
    
    def test_divide(self):
        """测试除法"""
        result = self.calc.divide(10, 2)
        self.assertEqual(result, 5)
    
    def test_divide_by_zero(self):
        """测试除零异常"""
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)
    
    @patch('requests.get')
    def test_fetch_data(self, mock_get):
        """测试网络请求"""
        # 配置mock
        mock_response = MagicMock()
        mock_response.json.return_value = {'data': 'test'}
        mock_get.return_value = mock_response
        
        # 执行测试
        result = self.calc.fetch_data('http://example.com')
        
        # 验证结果
        self.assertEqual(result, {'data': 'test'})
        mock_get.assert_called_once_with('http://example.com')

# 运行测试
if __name__ == '__main__':
    unittest.main()
```

### 4. pytest基础
```python
import pytest
from unittest.mock import patch, MagicMock

# 被测试的代码
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
    
    def is_valid_email(self):
        return '@' in self.email and '.' in self.email

def process_users(users):
    valid_users = [user for user in users if user.is_valid_email()]
    return len(valid_users)

# 测试函数
def test_user_creation():
    """测试用户创建"""
    user = User("Alice", "alice@example.com")
    assert user.name == "Alice"
    assert user.email == "alice@example.com"

def test_valid_email():
    """测试有效邮箱"""
    user = User("Bob", "bob@example.com")
    assert user.is_valid_email() is True

def test_invalid_email():
    """测试无效邮箱"""
    user = User("Charlie", "charlie")
    assert user.is_valid_email() is False

@pytest.mark.parametrize("email,expected", [
    ("valid@example.com", True),
    ("invalid-email", False),
    ("another@valid.com", True),
    ("", False),
])
def test_email_validation_parametrized(email, expected):
    """参数化测试邮箱验证"""
    user = User("Test", email)
    assert user.is_valid_email() == expected

def test_process_users():
    """测试用户处理"""
    users = [
        User("Alice", "alice@example.com"),
        User("Bob", "invalid-email"),
        User("Charlie", "charlie@test.org")
    ]
    assert process_users(users) == 2

# fixture示例
@pytest.fixture
def sample_user():
    """创建样本用户fixture"""
    return User("Test", "test@example.com")

def test_user_with_fixture(sample_user):
    """使用fixture的测试"""
    assert sample_user.name == "Test"
    assert sample_user.email == "test@example.com"

# mock示例
@patch('requests.get')
def test_api_call(mock_get):
    """测试API调用"""
    # 配置mock
    mock_get.return_value.json.return_value = {"status": "success"}
    
    # 调用被测试的函数
    # result = some_api_function()
    
    # 验证mock被正确调用
    mock_get.assert_called_once()

# 异常测试
def test_zero_division():
    """测试除零异常"""
    with pytest.raises(ZeroDivisionError):
        1 / 0

# 跳过测试
@pytest.mark.skip(reason="暂时跳过此测试")
def test_skipped():
    assert False

# 条件跳过
import sys
@pytest.mark.skipif(sys.version_info < (3, 8), reason="需要Python 3.8+")
def test_python_version():
    pass

# 标记慢速测试
@pytest.mark.slow
def test_slow_operation():
    import time
    time.sleep(2)
    assert True
```

### 5. Mock和Patch
```python
from unittest.mock import Mock, MagicMock, patch, call
import requests

# Mock对象
def test_mock_basic():
    # 创建mock对象
    mock_obj = Mock()
    mock_obj.method.return_value = "mocked result"
    
    # 调用mock方法
    result = mock_obj.method()
    assert result == "mocked result"
    
    # 验证方法被调用
    mock_obj.method.assert_called_once()

# MagicMock提供更多默认魔法方法
def test_magic_mock():
    mock_dict = MagicMock()
    mock_dict.__getitem__.return_value = "value"
    
    # 可以像字典一样使用
    result = mock_dict['key']
    assert result == "value"

# patch装饰器
@patch('requests.get')
def test_patch_decorator(mock_get):
    # 配置mock
    mock_response = Mock()
    mock_response.json.return_value = {'key': 'value'}
    mock_get.return_value = mock_response
    
    # 调用被测试的代码
    response = requests.get('http://example.com')
    
    # 验证
    assert response.json() == {'key': 'value'}
    mock_get.assert_called_once_with('http://example.com')

# patch上下文管理器
def test_patch_context_manager():
    with patch('requests.get') as mock_get:
        # 配置mock
        mock_response = Mock()
        mock_response.json.return_value = {'key': 'value'}
        mock_get.return_value = mock_response
        
        # 调用被测试的代码
        response = requests.get('http://example.com')
        
        # 验证
        assert response.json() == {'key': 'value'}
        mock_get.assert_called_once_with('http://example.com')

# patch对象属性
class Database:
    def connect(self):
        # 实际的数据库连接逻辑
        pass

class UserService:
    def __init__(self):
        self.db = Database()
    
    def get_user(self, user_id):
        self.db.connect()
        # 获取用户逻辑
        return {'id': user_id, 'name': 'Test User'}

@patch.object(Database, 'connect')
def test_patch_object(mock_connect):
    service = UserService()
    user = service.get_user(1)
    
    assert user['id'] == 1
    mock_connect.assert_called_once()

# 验证调用次数和参数
def test_call_verification():
    mock_obj = Mock()
    
    # 调用方法多次
    mock_obj.method(1, 2, key='value')
    mock_obj.method(3, 4)
    
    # 验证调用次数
    assert mock_obj.method.call_count == 2
    
    # 验证调用参数
    mock_obj.method.assert_has_calls([
        call(1, 2, key='value'),
        call(3, 4)
    ])
```

### 6. 测试覆盖率
```python
# 示例代码 (math_utils.py)
def factorial(n):
    """计算阶乘"""
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def is_prime(n):
    """判断是否为质数"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# 测试代码 (test_math_utils.py)
import pytest
from math_utils import factorial, is_prime

def test_factorial_positive():
    assert factorial(5) == 120
    assert factorial(0) == 1
    assert factorial(1) == 1

def test_factorial_negative():
    with pytest.raises(ValueError):
        factorial(-1)

def test_is_prime():
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(17) is True
    assert is_prime(1) is False
    assert is_prime(0) is False

# 运行测试并生成覆盖率报告
# pip install pytest-cov
# pytest --cov=math_utils test_math_utils.py
# pytest --cov=math_utils --cov-report=html test_math_utils.py
```

## 常见面试问题

### 1. unittest和pytest有什么区别？
答：unittest和pytest是Python中两个主要的测试框架，它们有以下区别：

```python
# unittest示例
import unittest

class TestMath(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(1 + 1, 2)
    
    def test_subtraction(self):
        self.assertEqual(3 - 1, 2)

if __name__ == '__main__':
    unittest.main()

# pytest示例
def test_addition():
    assert 1 + 1 == 2

def test_subtraction():
    assert 3 - 1 == 2

# 主要区别：

# 1. 语法简洁性
# unittest需要继承TestCase类，使用self.assert*方法
# pytest直接使用assert语句，更简洁

# 2. 测试发现
# unittest需要特定的命名约定(test_*方法)
# pytest更灵活，支持多种命名方式

# 3. fixture支持
# unittest使用setUp/tearDown方法
# pytest使用fixture，更灵活和强大

# 4. 参数化测试
# unittest需要手动实现
# pytest内置支持@parametrize装饰器

# 5. 插件生态系统
# unittest功能相对固定
# pytest有丰富的插件生态系统
```

### 2. 什么是测试驱动开发(TDD)？
答：测试驱动开发是一种软件开发方法论，遵循"红-绿-重构"循环：

```python
# TDD示例：开发一个字符串反转函数

# 第1步：编写失败的测试（红色）
def test_reverse_string():
    assert reverse_string("hello") == "olleh"

# 运行测试会失败，因为reverse_string函数还不存在

# 第2步：编写最小实现使测试通过（绿色）
def reverse_string(s):
    return s[::-1]  # 最简单的实现

# 第3步：添加更多测试用例
def test_reverse_empty_string():
    assert reverse_string("") == ""

def test_reverse_single_char():
    assert reverse_string("a") == "a"

def test_reverse_palindrome():
    assert reverse_string("aba") == "aba"

# 第4步：重构实现（如果需要）
def reverse_string(s):
    """反转字符串"""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return s[::-1]

# 第5步：处理边界情况
def test_reverse_non_string():
    with pytest.raises(TypeError):
        reverse_string(123)

# TDD的好处：
# 1. 更好的设计：迫使开发者思考接口设计
# 2. 更高的测试覆盖率
# 3. 更少的缺陷
# 4. 更清晰的需求理解
# 5. 更自信的重构
```

### 3. Mock、Stub和Fake有什么区别？
答：
- **Mock**：验证行为的对象，关注方法是否被正确调用
- **Stub**：提供预设响应的对象，不关心行为验证
- **Fake**：具有工作实现但简化的对象

```python
# Stub示例：提供预设响应
class EmailServiceStub:
    def send_email(self, to, subject, body):
        # 不真正发送邮件，只是模拟成功
        return True

# Mock示例：验证行为
from unittest.mock import Mock

def test_notification_service():
    email_service = Mock()
    notification_service = NotificationService(email_service)
    
    notification_service.send_notification("user@example.com", "Hello")
    
    # 验证email_service的send_email方法被调用
    email_service.send_email.assert_called_once_with(
        "user@example.com", 
        "Notification", 
        "Hello"
    )

# Fake示例：简化但工作的实现
class FakeDatabase:
    def __init__(self):
        self.data = {}
    
    def save(self, key, value):
        self.data[key] = value
    
    def get(self, key):
        return self.data.get(key)

# 使用场景：
# 1. Stub：当你只需要特定的返回值时
# 2. Mock：当你需要验证交互时
# 3. Fake：当你需要一个简化的实现时
```

### 4. 如何处理测试中的随机性？
答：处理测试中的随机性有几种方法：

```python
import random
import unittest.mock

# 方法1：使用固定的随机种子
def test_with_fixed_seed():
    random.seed(42)  # 固定种子
    result = random.random()
    assert result == 0.6394267984578837  # 固定的结果

# 方法2：mock随机函数
@unittest.mock.patch('random.randint')
def test_with_mocked_random(mock_randint):
    mock_randint.return_value = 5  # 总是返回5
    
    result = some_function_that_uses_random()
    assert result == expected_result_based_on_5

# 方法3：依赖注入
class DataProcessor:
    def __init__(self, random_func=None):
        self.random_func = random_func or random.randint
    
    def process_with_randomness(self, data):
        threshold = self.random_func(1, 10)
        return [x for x in data if x > threshold]

def test_with_injected_random():
    processor = DataProcessor(lambda a, b: 7)  # 总是返回7
    result = processor.process_with_randomness([1, 5, 8, 10])
    assert result == [8, 10]

# 方法4：使用pytest的fixture
@pytest.fixture
def fixed_random():
    with unittest.mock.patch('random.randint') as mock_rand:
        mock_rand.return_value = 5
        yield mock_rand

def test_with_fixture(fixed_random):
    result = some_function_that_uses_random()
    assert result == expected_result
    fixed_random.assert_called()
```

### 5. 什么是测试覆盖率？100%覆盖率意味着什么？
答：测试覆盖率是衡量测试完整性的指标，表示代码中有多少被测试执行过。

```python
# 示例代码
def calculate_discount(price, customer_type):
    """根据客户类型计算折扣"""
    if price <= 0:
        raise ValueError("Price must be positive")
    
    if customer_type == "premium":
        return price * 0.2
    elif customer_type == "regular":
        return price * 0.1
    else:
        return 0

# 基本测试 - 行覆盖率100%，但分支覆盖率不足
def test_calculate_discount_basic():
    assert calculate_discount(100, "premium") == 20

# 完整测试 - 行覆盖率和分支覆盖率都100%
def test_calculate_discount_complete():
    # 测试正常情况
    assert calculate_discount(100, "premium") == 20
    assert calculate_discount(100, "regular") == 10
    assert calculate_discount(100, "unknown") == 0
    
    # 测试边界情况
    assert calculate_discount(0.01, "premium") == 0.01 * 0.2
    
    # 测试异常情况
    with pytest.raises(ValueError):
        calculate_discount(-10, "premium")
    
    with pytest.raises(ValueError):
        calculate_discount(0, "premium")

# 测试覆盖率工具使用
# pip install pytest-cov
# pytest --cov=. --cov-report=term-missing

# 覆盖率报告示例：
# Name                  Stmts   Miss  Cover   Missing
# ---------------------------------------------------
# calculator.py            10      0   100%
# utils.py                 20      5    75%   15-20
# ---------------------------------------------------
# TOTAL                    30      5    83%

# 100%覆盖率不意味着：
# 1. 代码没有缺陷
# 2. 所有边界情况都被测试
# 3. 性能问题被发现
# 4. 安全问题被排除
```

## 最佳实践

### 1. 测试组织结构
```python
# 推荐的项目结构
project/
├── src/
│   ├── __init__.py
│   ├── calculator.py
│   └── user_service.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # pytest配置和共享fixtures
│   ├── test_calculator.py   # 对应模块的测试
│   ├── test_user_service.py
│   └── integration/         # 集成测试
│       ├── __init__.py
│       └── test_api.py
├── pytest.ini               # pytest配置文件
└── requirements-test.txt    # 测试依赖

# conftest.py示例
import pytest
from unittest.mock import Mock

@pytest.fixture
def mock_database():
    """提供mock数据库连接"""
    return Mock()

@pytest.fixture
def sample_users():
    """提供样本用户数据"""
    return [
        {"id": 1, "name": "Alice", "email": "alice@example.com"},
        {"id": 2, "name": "Bob", "email": "bob@example.com"}
    ]

# pytest.ini配置
"""
[tool:pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = 
    --verbose
    --strict-markers
    --cov=src
    --cov-report=html
    --cov-report=term-missing
markers =
    slow: marks tests as slow
    integration: marks tests as integration tests
"""
```

### 2. 测试命名规范
```python
# 好的测试命名
def test_calculate_total_with_valid_items():
    """测试使用有效商品计算总价"""
    pass

def test_calculate_total_with_empty_cart():
    """测试空购物车计算总价"""
    pass

def test_calculate_total_with_negative_price_raises_error():
    """测试负价格商品抛出异常"""
    pass

# 使用描述性名称
class TestUserAuthentication:
    def test_successful_login_with_valid_credentials(self):
        pass
    
    def test_login_fails_with_invalid_password(self):
        pass
    
    def test_login_fails_with_nonexistent_user(self):
        pass
    
    def test_login_locks_account_after_three_failed_attempts(self):
        pass

# 避免的命名
def test_1():  # 不描述测试内容
    pass

def test_user():  # 太宽泛
    pass

def test_this_function_works():  # 冗余描述
    pass
```

### 3. Fixture最佳实践
```python
import pytest
from unittest.mock import Mock

# 1. 使用适当的scope
@pytest.fixture(scope="session")
def database_connection():
    """会话级别的fixture，整个测试会话只创建一次"""
    # 创建数据库连接
    conn = create_database_connection()
    yield conn
    # 清理资源
    conn.close()

@pytest.fixture(scope="function")
def fresh_user():
    """函数级别的fixture，每个测试函数都会创建"""
    user = create_test_user()
    yield user
    # 清理用户数据
    delete_test_user(user.id)

# 2. 参数化fixture
@pytest.fixture(params=["mysql", "postgresql", "sqlite"])
def database_backend(request):
    """为不同数据库后端提供测试"""
    return request.param

def test_database_operations(database_backend):
    # 会为每个数据库后端运行一次测试
    pass

# 3. 组合fixture
@pytest.fixture
def authenticated_client(mock_database, sample_user):
    """组合多个fixture创建认证客户端"""
    client = APIClient()
    client.authenticate(sample_user)
    client.set_database(mock_database)
    return client

# 4. autouse fixture自动应用
@pytest.fixture(autouse=True)
def setup_test_environment():
    """自动应用于所有测试"""
    # 设置测试环境
    os.environ["TESTING"] = "true"
    yield
    # 清理
    os.environ.pop("TESTING", None)
```

### 4. Mock最佳实践
```python
from unittest.mock import Mock, patch, MagicMock

# 1. 只mock需要的部分
# 不好的做法：mock整个模块
@patch('requests')
def test_bad_mocking(mock_requests):
    pass

# 好的做法：mock具体函数
@patch('requests.get')
def test_good_mocking(mock_get):
    pass

# 2. 避免过度指定
# 不好的做法：过度指定返回值
mock_obj.method.return_value = Mock(spec=SomeClass, attr1="value1", attr2="value2")

# 好的做法：只指定需要的属性
mock_obj.method.return_value.attr1 = "value1"

# 3. 使用side_effect模拟异常和不同行为
def test_exception_handling():
    mock_service = Mock()
    mock_service.process.side_effect = ValueError("Processing failed")
    
    with pytest.raises(ValueError):
        mock_service.process()

# 4. 验证mock调用
def test_service_interaction():
    mock_dependency = Mock()
    service = Service(mock_dependency)
    
    service.do_something()
    
    # 验证调用
    mock_dependency.method.assert_called_once_with(expected_arg)
    
    # 验证调用次数
    assert mock_dependency.method.call_count == 1

# 5. 使用Mock的spec参数确保接口一致性
class RealService:
    def process(self, data):
        pass
    
    def validate(self, data):
        pass

# 好的做法：使用spec
mock_service = Mock(spec=RealService)
# 这样如果调用不存在的方法会抛出AttributeError
```

### 5. 性能和可靠性
```python
import pytest
import time

# 1. 标记慢速测试
@pytest.mark.slow
def test_long_running_operation():
    """标记为慢速测试"""
    time.sleep(5)
    assert True

# 运行时可以跳过慢速测试
# pytest -m "not slow"

# 2. 并行测试
# pip install pytest-xdist
# pytest -n auto  # 自动并行运行

# 3. 测试隔离
def test_database_modification_does_not_affect_other_tests():
    """确保测试之间不互相影响"""
    # 每个测试应该使用独立的数据
    user_id = create_unique_test_user()
    # 测试逻辑
    delete_test_user(user_id)  # 清理

# 4. 避免测试间的依赖
# 不好的做法：测试间有依赖
def test_step_1_creates_resource():
    global resource_id
    resource_id = create_resource()

def test_step_2_uses_resource():
    assert resource_id is not None  # 依赖test_step_1

# 好的做法：每个测试独立
def test_resource_creation():
    resource_id = create_resource()
    assert resource_id is not None
    delete_resource(resource_id)

def test_resource_usage():
    resource_id = create_resource()
    result = use_resource(resource_id)
    assert result is not None
    delete_resource(resource_id)
```

## 快速入门提示

1. **环境搭建**：
   ```bash
   # 安装pytest
   pip install pytest
   
   # 安装常用插件
   pip install pytest-cov pytest-html pytest-xdist
   
   # 创建基本项目结构
   mkdir my_project
   cd my_project
   mkdir src tests
   touch src/__init__.py tests/__init__.py
   ```

2. **第一个测试**：
   ```python
   # src/calculator.py
   def add(a, b):
       return a + b
   
   # tests/test_calculator.py
   from src.calculator import add
   
   def test_add():
       assert add(2, 3) == 5
       assert add(-1, 1) == 0
   
   # 运行测试
   # pytest tests/test_calculator.py
   ```

3. **常用pytest命令**：
   ```bash
   # 运行所有测试
   pytest
   
   # 运行特定文件
   pytest tests/test_module.py
   
   # 运行特定测试
   pytest tests/test_module.py::test_function_name
   
   # 详细输出
   pytest -v
   
   # 显示覆盖率
   pytest --cov=src
   
   # 生成HTML覆盖率报告
   pytest --cov=src --cov-report=html
   
   # 并行运行
   pytest -n 4
   ```

4. **学习路径**：
   - 掌握基本断言和测试函数编写
   - 学习fixture的使用
   - 实践mock和patch技术
   - 了解测试组织和最佳实践
   - 学习覆盖率工具使用
   - 探索高级特性如参数化测试

5. **推荐资源**：
   - pytest官方文档：https://docs.pytest.org/
   - 《Effective Python Testing》
   - Python官方unittest文档
   - 《Test-Driven Development with Python》