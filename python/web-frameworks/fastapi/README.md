# FastAPI框架详解

## 核心概念速查

### 1. FastAPI框架概述
- **全称**：FastAPI
- **类型**：现代、快速（高性能）的Web框架
- **创建者**：Sebastián Ramírez (tiangolo)
- **发布年份**：2018年
- **核心特性**：
  - 高性能，接近NodeJS和Go的性能
  - 基于Python 3.7+的类型提示
  - 自动生成交互式API文档（Swagger UI和ReDoc）
  - 自动数据验证和序列化
  - 支持异步编程
  - 易于学习和使用
- **官方网站**：[https://fastapi.tiangolo.com/](https://fastapi.tiangolo.com/)

### 2. FastAPI的主要优势
- **速度**：非常高的性能，与NodeJS和Go相当
- **快速编码**：比传统框架快约200%-300%
- **更少的错误**：减少约40%的人为错误
- **直观**：强大的编辑器支持，自动补全 everywhere
- **易于使用**：设计易于使用和学习，减少时间阅读文档
- **简短**：最小化代码重复，每个参数声明具有多个功能
- **健壮**：获得生产环境就绪代码，具有自动交互式文档
- **标准化**：基于开放标准（JSON Schema、OpenAPI）

### 3. FastAPI项目结构
```bash
# FastAPI项目推荐结构
fastapi-project/
    app/
        __init__.py
        main.py                 # 应用入口
        api/                    # API路由
            __init__.py
            v1/                 # API版本1
                __init__.py
                routes/         # 路由定义
                    __init__.py
                    users.py
                    items.py
                api.py          # API路由聚合
        core/                   # 核心配置和安全
            __init__.py
            config.py           # 配置管理
            security.py         # 安全相关
        models/                 # 数据模型
            __init__.py
            user.py
            item.py
        schemas/                # Pydantic模型/序列化器
            __init__.py
            user.py
            item.py
        database/               # 数据库相关
            __init__.py
            session.py          # 数据库会话
            base.py             # 基础模型类
        crud/                   # 数据库操作
            __init__.py
            user.py
            item.py
        utils/                  # 工具函数
            __init__.py
            helpers.py
    tests/                      # 测试文件
        __init__.py
        test_users.py
        test_items.py
    alembic/                    # 数据库迁移
    requirements.txt            # 依赖列表
    Dockerfile                  # Docker配置
    docker-compose.yml          # Docker编排
```

### 4. FastAPI核心组件详解

#### 基本应用和路由
```python
# main.py
from fastapi import FastAPI, HTTPException, Depends, status
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

# 创建FastAPI应用实例
app = FastAPI(
    title="我的FastAPI应用",
    description="一个使用FastAPI构建的示例应用",
    version="0.1.0"
)

# Pydantic模型定义
class ItemBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

class ItemCreate(ItemBase):
    pass

class ItemUpdate(ItemBase):
    name: Optional[str] = None
    price: Optional[float] = None

class Item(ItemBase):
    id: int
    owner_id: int
    
    class Config:
        orm_mode = True

class UserBase(BaseModel):
    email: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool
    items: List[Item] = []
    
    class Config:
        orm_mode = True

# 内存数据存储（实际项目中应该使用数据库）
fake_users_db = {}
fake_items_db = {}

# 基本路由
@app.get("/")
async def root():
    return {"message": "欢迎使用FastAPI!"}

@app.get("/items/{item_id}", response_model=Item)
async def read_item(item_id: int):
    if item_id not in fake_items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return fake_items_db[item_id]

@app.post("/items/", response_model=Item)
async def create_item(item: ItemCreate):
    item_id = len(fake_items_db) + 1
    fake_item = Item(**item.dict(), id=item_id, owner_id=1)
    fake_items_db[item_id] = fake_item
    return fake_item

@app.put("/items/{item_id}", response_model=Item)
async def update_item(item_id: int, item: ItemUpdate):
    if item_id not in fake_items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    
    stored_item = fake_items_db[item_id]
    update_data = item.dict(skip_defaults=True)
    
    for field in stored_item.__fields__:
        if field in update_data:
            setattr(stored_item, field, update_data[field])
            
    fake_items_db[item_id] = stored_item
    return stored_item

@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    if item_id not in fake_items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    
    del fake_items_db[item_id]
    return {"message": "Item deleted successfully"}

# 查询参数和字符串校验
from fastapi import Query

@app.get("/items/")
async def read_items(
    skip: int = 0, 
    limit: int = 10,
    q: Optional[str] = Query(None, min_length=3, max_length=50)
):
    items = list(fake_items_db.values())[skip : skip + limit]
    if q:
        items = [item for item in items if q.lower() in item.name.lower()]
    return items

# 路径参数和数值校验
from fastapi import Path

@app.get("/items/{item_id}")
async def read_item_advanced(
    item_id: int = Path(..., title="物品ID", ge=1),
    q: Optional[str] = Query(None, alias="item-query")
):
    results = {"item_id": item_id}
    if q:
        results.update({"q": q})
    return results
```

#### 依赖注入系统
```python
# dependencies.py
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta
from typing import Optional

# 密码哈希上下文
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2密码流
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# 密钥和算法配置（实际项目中应从环境变量读取）
SECRET_KEY = "your-secret-key-here"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# 用户模型
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

class UserInDB(User):
    hashed_password: str

# 工具函数
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def get_user(db, username: str):
    if username in db:
        user_dict = db[username]
        return UserInDB(**user_dict)

def authenticate_user(db, username: str, password: str):
    user = get_user(db, username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# 依赖项
async def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
    except JWTError:
        raise credentials_exception
    user = get_user(fake_users_db, username=token_data.username)
    if user is None:
        raise credentials_exception
    return user

async def get_current_active_user(current_user: User = Depends(get_current_user)):
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user

# 在路由中使用依赖项
@app.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(fake_users_db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/users/me/", response_model=User)
async def read_users_me(current_user: User = Depends(get_current_active_user)):
    return current_user
```

#### 异步数据库操作
```python
# database.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./sql_app.db"
# SQLALCHEMY_DATABASE_URL = "postgresql://user:password@postgresserver/db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# models.py
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    
    items = relationship("Item", back_populates="owner")

class Item(Base):
    __tablename__ = "items"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"))
    
    owner = relationship("User", back_populates="items")

# crud.py
from sqlalchemy.orm import Session
from . import models, schemas

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

def create_user(db: Session, user: schemas.UserCreate):
    fake_hashed_password = user.password + "notreallyhashed"
    db_user = models.User(email=user.email, hashed_password=fake_hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_items(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Item).offset(skip).limit(limit).all()

def create_user_item(db: Session, item: schemas.ItemCreate, user_id: int):
    db_item = models.Item(**item.dict(), owner_id=user_id)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item
```

## 常见面试问题

### 1. FastAPI相比其他Python Web框架有什么优势？
答：FastAPI相比其他框架的优势主要包括：

1. **高性能**：基于Starlette和Pydantic，性能接近NodeJS和Go
2. **自动文档**：自动生成交互式API文档(Swagger UI和ReDoc)
3. **类型提示**：充分利用Python 3.7+的类型提示功能
4. **自动验证**：基于类型提示自动进行数据验证和序列化
5. **编辑器支持**：强大的IDE自动补全和错误检查
6. **易于学习**：基于标准Python类型提示，学习曲线平缓
7. **异步支持**：原生支持异步编程

### 2. Pydantic在FastAPI中起到什么作用？
答：Pydantic在FastAPI中扮演着核心角色：

```python
from pydantic import BaseModel, validator, Field
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    email: str
    password: str = Field(..., min_length=8)
    age: Optional[int] = Field(None, ge=0, le=150)
    created_at: datetime = Field(default_factory=datetime.now)
    
    @validator('email')
    def validate_email(cls, v):
        if '@' not in v:
            raise ValueError('无效的邮箱地址')
        return v.lower()
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('密码长度至少8位')
        return v

# FastAPI会自动使用这些验证规则
@app.post("/users/")
async def create_user(user: UserCreate):
    # user对象已经被验证和解析
    return user
```

### 3. FastAPI如何处理依赖注入？
答：FastAPI拥有强大的依赖注入系统：

```python
from fastapi import Depends, Header, HTTPException

# 简单依赖
async def common_parameters(q: Optional[str] = None, skip: int = 0, limit: int = 100):
    return {"q": q, "skip": skip, "limit": limit}

@app.get("/items/")
async def read_items(commons: dict = Depends(common_parameters)):
    return commons

# 类作为依赖
class CommonQueryParams:
    def __init__(self, q: Optional[str] = None, skip: int = 0, limit: int = 100):
        self.q = q
        self.skip = skip
        self.limit = limit

@app.get("/items2/")
async def read_items2(commons: CommonQueryParams = Depends()):
    return commons

# 子依赖
async def verify_token(x_token: str = Header(...)):
    if x_token != "fake-super-secret-token":
        raise HTTPException(status_code=400, detail="X-Token header invalid")

async def verify_key(x_key: str = Header(...)):
    if x_key != "fake-super-secret-key":
        raise HTTPException(status_code=400, detail="X-Key header invalid")

@app.get("/items3/", dependencies=[Depends(verify_token), Depends(verify_key)])
async def read_items3():
    return [{"item": "Foo"}, {"item": "Bar"}]
```

### 4. FastAPI如何处理错误和异常？
答：FastAPI提供了多种处理错误的方式：

```python
from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI()

# 自定义HTTP异常处理
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": exc.detail}
    )

# 请求验证错误处理
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(
        status_code=422,
        content={"detail": exc.errors()}
    )

# 自定义异常
class UnicornException(Exception):
    def __init__(self, name: str):
        self.name = name

@app.exception_handler(UnicornException)
async def unicorn_exception_handler(request: Request, exc: UnicornException):
    return JSONResponse(
        status_code=418,
        content={"message": f"Oops! {exc.name} did something wrong!"},
    )

@app.get("/unicorns/{name}")
async def read_unicorn(name: str):
    if name == "yolo":
        raise UnicornException(name=name)
    return {"unicorn_name": name}
```

### 5. FastAPI如何实现安全认证？
答：FastAPI提供了多种安全认证方案：

```python
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext

# OAuth2密码流
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# 模拟用户数据库
fake_users_db = {
    "johndoe": {
        "username": "johndoe",
        "full_name": "John Doe",
        "email": "johndoe@example.com",
        "hashed_password": "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj/RK.PZvO.S",
        "disabled": False,
    }
}

# 获取当前用户
async def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
    except JWTError:
        raise credentials_exception
    user = get_user(fake_users_db, username=token_data.username)
    if user is None:
        raise credentials_exception
    return user

# 在路由中使用认证
@app.get("/users/me")
async def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user
```

## 最佳实践

### 1. 项目结构优化
```python
# 推荐的FastAPI项目结构
fastapi-app/
    app/
        __init__.py
        main.py                 # 应用入口
        api/                    # API路由
            __init__.py
            deps.py             # 通用依赖
            v1/                 # API版本1
                __init__.py
                api.py          # 路由聚合
                endpoints/      # 具体端点
                    __init__.py
                    users.py
                    items.py
        core/                   # 核心配置
            __init__.py
            config.py           # 配置管理
            security.py         # 安全相关
        models/                 # 数据库模型
            __init__.py
            user.py
            item.py
        schemas/                # Pydantic模型
            __init__.py
            user.py
            item.py
        crud/                   # 数据库操作
            __init__.py
            user.py
            item.py
        utils/                  # 工具函数
            __init__.py
            service.py
    tests/                      # 测试
        __init__.py
        api/                    # API测试
        conftest.py             # 测试配置
    alembic/                    # 数据库迁移
    scripts/                    # 脚本
    requirements/
        base.txt
        dev.txt
        prod.txt
```

### 2. 配置管理
```python
# core/config.py
from pydantic import BaseSettings, validator
from typing import List, Union, Optional
import secrets

class Settings(BaseSettings):
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = secrets.token_urlsafe(32)
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8  # 8 days
    BACKEND_CORS_ORIGINS: List[str] = []
    
    @validator("BACKEND_CORS_ORIGINS", pre=True)
    def assemble_cors_origins(cls, v: Union[str, List[str]]) -> Union[List[str], str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)
    
    PROJECT_NAME: str = "FastAPI应用"
    
    POSTGRES_SERVER: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    DATABASE_URL: Optional[str] = None
    
    @validator("DATABASE_URL", pre=True)
    def assemble_db_connection(cls, v: Optional[str], values: dict) -> str:
        if isinstance(v, str):
            return v
        return (
            f"postgresql://{values.get('POSTGRES_USER')}:{values.get('POSTGRES_PASSWORD')}@"
            f"{values.get('POSTGRES_SERVER')}/{values.get('POSTGRES_DB')}"
        )
    
    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()
```

### 3. CORS配置
```python
# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings

app = FastAPI(title=settings.PROJECT_NAME)

# CORS配置
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
```

### 4. 数据库会话管理
```python
# database/session.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from ..core.config import settings

engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 依赖项：获取数据库会话
def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 在路由中使用
@app.post("/users/", response_model=schemas.User)
def create_user(
    *,
    db: Session = Depends(get_db),
    user_in: schemas.UserCreate,
) -> models.User:
    user = crud.user.get_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this username already exists in the system.",
        )
    user = crud.user.create(db, obj_in=user_in)
    return user
```

### 5. 日志配置
```python
# core/logging.py
import logging
import sys
from typing import TextIO
from loguru import logger

class InterceptHandler(logging.Handler):
    def emit(self, record):
        try:
            level = logger.level(record.levelname).name
        except ValueError:
            level = record.levelno

        frame, depth = logging.currentframe(), 2
        while frame.f_code.co_filename == logging.__file__:
            frame = frame.f_back
            depth += 1

        logger.opt(depth=depth, exception=record.exc_info).log(
            level, record.getMessage()
        )

def setup_logging():
    logging.basicConfig(handlers=[InterceptHandler()], level=logging.INFO)
    
    logger.configure(
        handlers=[
            {
                "sink": sys.stdout,
                "level": "INFO",
                "format": "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
                         "<level>{level: <8}</level> | "
                         "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
                         "<level>{message}</level>",
            }
        ]
    )
    
    return logger

# 在main.py中使用
from .core.logging import setup_logging

logger = setup_logging()

@app.on_event("startup")
async def startup_event():
    logger.info("应用启动完成")
```

## 快速入门提示

1. **环境搭建**：
   ```bash
   pip install fastapi uvicorn
   mkdir fastapi-app && cd fastapi-app
   touch main.py
   ```

2. **第一个FastAPI应用**：
   ```python
   # main.py
   from fastapi import FastAPI
   
   app = FastAPI()
   
   @app.get("/")
   def read_root():
       return {"Hello": "World"}
   
   @app.get("/items/{item_id}")
   def read_item(item_id: int, q: str = None):
       return {"item_id": item_id, "q": q}
   
   # 运行: uvicorn main:app --reload
   ```

3. **安装常用扩展**：
   ```bash
   pip install pydantic sqlalchemy databases[postgresql] python-jose[cryptography] passlib[bcrypt] python-multipart email-validator
   ```

4. **开发服务器运行**：
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

5. **API文档访问**：
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

6. **学习路线**：
   - 理解FastAPI基本概念和路由系统
   - 学习Pydantic模型和数据验证
   - 掌握依赖注入系统
   - 实践数据库操作和SQLAlchemy
   - 学习安全认证和授权
   - 了解异步编程和性能优化
   - 实践部署FastAPI应用