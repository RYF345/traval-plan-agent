# 知行旅行 Python 重构课

这是一个独立的新项目，不污染原来的 Java/Spring Boot 项目。原项目只作为参考教材：

```text
C:\Users\ryl32\Downloads\zhixing_travel\zhixing_travel
```

我们的学习方式是渐进式重构：每一课只加一个机制，先能运行，再理解为什么这样拆。

## 第 1 课：API 骨架

这一课只学三个对应关系：

| Java/Spring Boot | Python/FastAPI | 作用 |
| --- | --- | --- |
| `Controller` | `router` | 接收 HTTP 请求 |
| `DTO` | `schema` | 描述请求和响应的数据形状 |
| `Service` | `service` | 放业务逻辑 |

你可以先把 FastAPI 理解成 Python 版的 Spring Boot Controller。

## 怎么运行

先进入项目目录：

```powershell
cd C:\Users\ryl32\Documents\deepresearch\zhixing_travel_python_course
```

安装依赖：

```powershell
python -m pip install -r requirements.txt
```

启动项目：

```powershell
python -m uvicorn app.main:app --reload --port 10010
```

打开接口文档：

```text
http://127.0.0.1:10010/docs
```

### 如果你遇到 `uvicorn 无法识别`

你遇到的报错是：

```text
uvicorn : 无法将“uvicorn”项识别为 cmdlet、函数、脚本文件或可运行程序的名称
```

意思是：PowerShell 找不到 `uvicorn` 这个命令。

最稳的解决方式是不要直接运行 `uvicorn`，而是用：

```powershell
python -m uvicorn app.main:app --reload --port 10010
```

这个命令的意思是：让当前 Python 去寻找并运行 `uvicorn` 模块。这样比直接敲 `uvicorn` 更不容易受 PATH 影响。

如果它提示 `No module named uvicorn`，说明依赖还没装成功，再运行：

```powershell
python -m pip install -r requirements.txt
```

## 项目结构

```text
zhixing_travel_python_course
|-- app
|   |-- main.py                 # 应用入口，相当于 Spring Boot 启动类
|   |-- config.py               # 配置入口，下一课连接 MySQL/Redis 会用
|   |-- schemas.py              # 请求/响应数据结构，相当于 DTO
|   |-- dependencies.py         # 公共依赖，比如当前用户
|   |-- routers                 # 接口层，相当于 controller
|   |   |-- user.py
|   |   |-- conversation.py
|   |   `-- travel.py
|   `-- services                # 业务层，相当于 service
|       |-- user_service.py
|       |-- conversation_service.py
|       `-- chat_service.py
|-- docs
|   `-- 02_database_setup.md
|   `-- 03_sqlalchemy_models.md
|   `-- 04_password_jwt.md
|   `-- 05_conversation_messages.md
|   `-- 06_chat_pipeline.md
|   `-- 07_llm_client.md
|-- scripts
|   `-- check_services.py
|   `-- init_database.py
|   `-- init_tables.py
|   `-- check_auth_flow.py
|   `-- check_message_flow.py
|   `-- check_llm.py
|-- .env.example
|-- COURSE_PLAN.md
|-- README_LEARNING.md
`-- requirements.txt
```

## 关键代码 1：应用入口

文件：`app/main.py`

```python
app = FastAPI(
    title="ZhiXing Travel Python API",
    version="0.1.0",
    root_path="/api",
)

app.include_router(user.router, prefix="/user", tags=["user"])
app.include_router(conversation.router, prefix="/conversation", tags=["conversation"])
app.include_router(travel.router, prefix="/travel", tags=["travel"])
```

这几行相当于告诉 FastAPI：

- `/api/user/...` 交给用户接口处理
- `/api/conversation/...` 交给会话接口处理
- `/api/travel/...` 交给旅行聊天接口处理

## 关键代码 2：统一返回格式

文件：`app/schemas.py`

```python
class ApiResult(BaseModel, Generic[T]):
    success: bool
    errCode: int | None = None
    errMsg: str | None = None
    data: T | None = None

    @classmethod
    def ok(cls, data: T | None = None):
        return cls(success=True, data=data)
```

它对应 Java 项目里的 `ApiResult<T>`。这样接口返回的数据形状会保持一致：

```json
{
  "success": true,
  "errCode": null,
  "errMsg": null,
  "data": {}
}
```

## 关键代码 3：用户接口

文件：`app/routers/user.py`

```python
@router.post("/login", response_model=ApiResult[UserInfo])
def login(request: LoginRequest):
    user_info = user_service.login(request)
    return ApiResult.ok(user_info)
```

这段对应 Java 里的：

```java
@PostMapping("/login")
public ApiResult<UserInfo> login(@RequestBody LoginRequest req)
```

你可以先记住一句话：`router` 负责接请求，真正的业务交给 `service`。

## 关键代码 4：用户业务

文件：`app/services/user_service.py`

```python
def login(self, request: LoginRequest) -> UserInfo:
    user = self._users_by_email.get(request.email)
    if not user or user["password"] != request.password:
        raise ValueError("邮箱或密码错误")

    return UserInfo(
        id=user["id"],
        username=user["username"],
        email=user["email"],
        preferences=None,
        token=f"dev-token-{user['id']}",
    )
```

这一版先用内存保存用户，所以重启服务后用户会消失。第 2 课我们会把这里换成数据库。

## 关键代码 5：流式聊天

文件：`app/routers/travel.py`

```python
@router.post("/chat")
async def chat(request: ChatRequest, user_id: str = Depends(current_user_id)):
    return StreamingResponse(
        stream_chat(user_id, request.sessionId, request.prompt),
        media_type="text/plain",
    )
```

这段对应 Java 里的 `Flux<String>`。现在先返回占位文本，后面再接大模型、RAG 和旅行规划 Agent。

## 本课已经有的接口

- `POST /api/user/register`
- `POST /api/user/login`
- `POST /api/user/logout`
- `GET /api/conversation/list`
- `POST /api/conversation/create`
- `GET /api/conversation/messages`
- `POST /api/travel/chat`
- `POST /api/travel/stream/chat`
- `POST /api/travel/normal/stream`

## 这一课先别纠结

用户、会话和消息现在先存在内存里，重启就没了。下一课再接数据库。

聊天接口现在先返回占位文本。后面会逐步接入大模型、RAG 文档和旅行规划 Agent。

## 下一课：真实 MySQL 和 Redis

你电脑里已经有 Docker 版 MySQL 和 Redis，所以第 2 课会接真实服务，不继续用假数据。

先看这份预备说明：

```text
docs/02_database_setup.md
```

你的 Docker 容器端口是：

```text
MySQL: 127.0.0.1:49152
Redis: 127.0.0.1:59000
```

填好 `.env` 后，可以先运行连接测试：

```powershell
python scripts/check_services.py
```

如果你看到 `No module named 'app'`，说明 Python 没从项目根目录启动。现在脚本已经做了兼容；最推荐还是先进入项目目录：

```powershell
cd C:\Users\ryl32\Documents\deepresearch\zhixing_travel_python_course
python scripts/check_services.py
```
