# 第 2 课预备：连接真实 MySQL 和 Redis

这一课开始，我们不再只用内存假数据。你电脑里已经有 Docker、MySQL、Redis，所以我们会把 Python 后端接到真实服务。

## 你现在的 Docker 状态

你贴出来的容器列表里，真正要看的两行是：

```text
mysql  0.0.0.0:49152->3306/tcp
redis  0.0.0.0:59000->6379/tcp
```

这句话的意思是：

```text
Windows 本机端口 49152  ->  Docker 里 MySQL 的 3306
Windows 本机端口 59000  ->  Docker 里 Redis 的 6379
```

所以 Python 不是连 `3306` 和 `6379`，而是连：

```text
MySQL: 127.0.0.1:49152
Redis: 127.0.0.1:59000
```

## 怎么看 Docker 端口

看到这种格式：

```text
0.0.0.0:49152->3306/tcp
```

只记左边那个端口：

```text
49152
```

因为你的 Python 程序运行在 Windows 上，它要先敲 Windows 的门。Docker 再把这个门转发给容器里的 MySQL。

## 填写 `.env`

先复制一份配置：

```powershell
copy .env.example .env
```

然后打开 `.env`，重点改 MySQL 密码：

```text
MYSQL_HOST=127.0.0.1
MYSQL_PORT=49152
MYSQL_USER=root
MYSQL_PASSWORD=你的MySQL密码
MYSQL_DATABASE=zhixing_travel

REDIS_HOST=127.0.0.1
REDIS_PORT=59000
REDIS_PASSWORD=
REDIS_DB=0
```

如果 Redis 没设置密码，`REDIS_PASSWORD=` 就留空。

## 测试连接

先安装依赖：

```powershell
python -m pip install -r requirements.txt
```

然后运行连接测试：

```powershell
python scripts/check_services.py
```

如果你在别的目录，也可以用完整路径运行：

```powershell
python C:\Users\ryl32\Documents\deepresearch\zhixing_travel_python_course\scripts\check_services.py
```

成功时你会看到类似：

```text
MySQL connected: 9.0.1
Redis connected: True
```

如果 MySQL 失败，最常见原因是密码不对，或者数据库 `zhixing_travel` 还没创建。

如果提示：

```text
Unknown database 'zhixing_travel'
```

说明 MySQL 能连上，账号密码也对，只是这个数据库还没创建。运行：

```powershell
python scripts/init_database.py
```

这个脚本只做一件事：

```sql
CREATE DATABASE IF NOT EXISTS zhixing_travel
```

如果 MySQL 密码里有 `@`、`#`、`:` 这类特殊字符，不需要你手动转义。项目里的 `app/config.py` 会用 SQLAlchemy 的 `URL.create(...)` 安全生成连接地址。

如果 Redis 失败并提示：

```text
Authentication required.
```

说明 Redis 设置了密码，需要在 `.env` 里填写：

```text
REDIS_PASSWORD=你的Redis密码
```

## Python 会怎么读取配置

文件：`app/config.py`

```python
class Settings(BaseSettings):
    mysql_host: str = "127.0.0.1"
    mysql_port: int = 3306
    mysql_user: str = "root"
    mysql_password: str = ""
    mysql_database: str = "zhixing_travel"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
```

这段代码的意思是：Python 启动时会读 `.env`，然后把配置放进 `Settings` 对象。

## 下一步会做什么

下一课我们会新增三层：

```text
models        数据表长什么样
database      怎么连接数据库
repositories  怎么增删改查
```

它们分别对应 Java 项目里的：

```text
model  -> SQLAlchemy model
mapper -> repository
XML    -> Python 查询代码
```
