# 第 4 课：密码哈希和 JWT

这一课对应原 Java 项目里的三块：

| Java 项目 | Python 项目 | 作用 |
| --- | --- | --- |
| `BCryptUtil` | `app/security.py` | 密码哈希和校验 |
| `AuthUtil` | `app/security.py` | 创建和解析 JWT |
| `CollectionInterceptor` | `app/dependencies.py` | 从请求头读取当前用户 |

## 为什么不能明文保存密码

如果数据库里直接保存：

```text
password=123456
```

数据库泄露时，用户密码就直接暴露了。

现在注册时会保存哈希：

```python
password=hash_password(request.password)
```

哈希不是加密，不能反推出原密码。登录时用 `verify_password(...)` 判断用户输入是否匹配。

## 关键代码 1：密码哈希

文件：`app/security.py`

```python
def hash_password(password: str) -> str:
    password_bytes = password.encode("utf-8")
    return bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode("utf-8")

def verify_password(password: str, hashed_password: str) -> bool:
    password_bytes = password.encode("utf-8")
    hashed_bytes = hashed_password.encode("utf-8")
    return bcrypt.checkpw(password_bytes, hashed_bytes)
```

这对应 Java 的 `BCryptUtil.encode(...)` 和 `BCryptUtil.check(...)`。

这里直接使用 `bcrypt`，没有再包一层 `passlib`。原因是新版 `bcrypt` 和旧版 `passlib` 在某些环境里会出现一个不影响运行、但很烦人的版本读取警告。

## 关键代码 2：创建 JWT

文件：`app/security.py`

```python
payload = {"uid": user_id, "exp": expires_at}
return jwt.encode(payload, settings.auth_secret, algorithm=settings.auth_algorithm)
```

JWT 里只放用户 id，也就是 `uid`。这和原 Java 项目里的 `AuthUtil.createToken(uid)` 是一个思路。

## 关键代码 3：从请求头取当前用户

文件：`app/dependencies.py`

```python
def current_user_id(authorization: str | None = Header(default=None)) -> str:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401)

    token = authorization.removeprefix("Bearer ").strip()
    user_id = read_user_id_from_token(token)
```

这对应 Java 的 `CollectionInterceptor`。

## 怎么自测

先确保表已经创建：

```powershell
python scripts/init_tables.py
```

然后运行：

```powershell
python scripts/check_auth_flow.py
```

成功时会看到：

```text
Registered: lesson-xxxx@example.com
JWT user id: ...
Conversation created: ...
```

这说明注册、登录、JWT、创建会话已经串起来了。
