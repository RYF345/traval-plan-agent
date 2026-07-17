# 知行旅行 Python 重构课程路线

这个目录是全新的 Python 重构项目，不直接改原来的 Java/Spring Boot 项目。

原项目只作为参照教材：

```text
C:\Users\ryl32\Downloads\zhixing_travel\zhixing_travel
```

## 学习方式

我们采用“小步迁移”的方式：

1. 每一课只新增一个机制。
2. 每一课先解释 Java 里对应的写法，再看 Python 里的替代写法。
3. 每一课都保持项目可运行。
4. 不一次性塞大段代码，先看懂结构，再补功能。

## 课程路线

| 课次 | 主题 | Java 参照 | Python 目标 |
| --- | --- | --- | --- |
| 第 1 课 | API 骨架 | `controller`、`dto`、`service` | FastAPI `router`、Pydantic `schema`、业务 `service` |
| 第 2 课 | 真实 MySQL/Redis 连接 | Docker、MyBatis Mapper、Redis | `.env`、SQLAlchemy、redis-py |
| 第 3 课 | 数据库层 | MyBatis Mapper、XML | SQLAlchemy Model、Repository |
| 第 4 课 | 统一返回和错误 | `ApiResult`、`GlobalExceptionHandler` | 统一响应模型、异常处理 |
| 第 5 课 | 用户注册登录 | `UserServiceImpl`、JWT、BCrypt | 密码哈希、JWT、登录态 |
| 第 6 课 | 会话和消息 | `ConversationService`、`MessageService` | 会话表、消息表、分页 |
| 第 7 课 | 流式聊天 | `Flux<String>` | `StreamingResponse` |
| 第 8 课 | RAG 文档 | `docs/rag`、RAG 工具类 | 文档加载、切分、检索 |
| 第 9 课 | 旅行 Agent | `agent` 包 | Python 版规划流程 |
| 第 10 课 | 测试和启动 | Spring Boot Test、Maven | pytest、启动脚本、接口自测 |

## 当前进度

已完成：

- 第 1 课：Python API 骨架
- 第 2 课：连接真实 MySQL，Redis 等待密码
- 第 3 课第一部分：SQLAlchemy 表结构和 Repository
- 第 4 课第一部分：密码哈希和 JWT
- 第 5 课第一部分：会话和消息落库
- 第 6 课第一部分：聊天流程骨架
- 第 7 课第一部分：接入可切换的大模型 API 客户端

第 2 课会接入你本机 Docker 里的真实 MySQL 和 Redis。预备说明见：

```text
docs/02_database_setup.md
docs/03_sqlalchemy_models.md
docs/04_password_jwt.md
docs/05_conversation_messages.md
docs/06_chat_pipeline.md
docs/07_llm_client.md
```

你现在可以先只理解三个对应关系：

```text
Controller -> Router
DTO        -> Schema
Service    -> Service
```

这三个词看懂了，后面的数据库、登录、聊天、RAG 都是在这个骨架上慢慢长出来。
