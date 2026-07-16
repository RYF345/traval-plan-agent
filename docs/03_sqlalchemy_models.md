# 第 3 课：把 MyBatis Mapper 换成 SQLAlchemy

这一课的目标：用户、会话、消息不再存在内存里，而是写入 MySQL。

## 先看对应关系

| Java 项目 | Python 项目 | 作用 |
| --- | --- | --- |
| `model/User.java` | `app/models.py` | 描述数据库表 |
| `mapper/UserMapper.java` | `app/repositories.py` | 写查询和保存逻辑 |
| `application.yml` 数据库配置 | `.env` + `app/config.py` | 保存连接信息 |
| MyBatis 自动注入 Mapper | FastAPI `Depends(get_db)` | 给接口提供数据库连接 |

## 关键代码 1：数据库连接

文件：`app/database.py`

```python
engine = create_engine(settings.mysql_url, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
```

`engine` 可以理解成“数据库连接工厂”。它不会直接代表一张表，只负责和 MySQL 建立连接。

## 关键代码 2：表结构

文件：`app/models.py`

```python
class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_id)
    username: Mapped[str] = mapped_column(String(80), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password: Mapped[str] = mapped_column(String(255), nullable=False)
```

这段对应 Java 里的实体类。区别是：Python 这里同时写了“字段类型”和“数据库约束”。

## 关键代码 3：查询逻辑

文件：`app/repositories.py`

```python
def get_user_by_email(db: Session, email: str) -> models.User | None:
    return db.scalar(select(models.User).where(models.User.email == email))
```

这就是 Python 版的 Mapper。以后复杂 SQL 都放这里，不塞进接口层。

## 关键代码 4：接口如何拿到数据库连接

文件：`app/routers/user.py`

```python
def login(request: LoginRequest, db: Session = Depends(get_db)):
    user_info = user_service.login(db, request)
    return ApiResult.ok(user_info)
```

`Depends(get_db)` 的意思是：每次请求进来，FastAPI 自动准备一个数据库会话，用完后关闭。

## 初始化表

先确保 `.env` 已经填好 MySQL 密码，然后运行：

```powershell
python scripts/init_database.py
python scripts/init_tables.py
```

第一条创建数据库，第二条创建表。

## 关于编辑器报红

如果你看到：

```text
无法解析导入 "sqlalchemy.engine"
```

但程序能运行，通常说明编辑器选的 Python 解释器和你运行命令用的 Python 不是同一个。

可以在 PowerShell 里看当前命令用的是哪个 Python：

```powershell
python -c "import sys; print(sys.executable)"
```

然后在编辑器里把 Python Interpreter 选成同一个路径。

这类报红叫“语言服务找不到包”，不是运行时报错。真正的运行结果以命令行为准。
