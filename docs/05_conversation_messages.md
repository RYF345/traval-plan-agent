# 第 5 课：会话和消息落库

这一课对应原 Java 项目里的：

| Java 项目 | Python 项目 | 作用 |
| --- | --- | --- |
| `ConversationServiceImpl` | `conversation_service.py` | 创建和列出会话 |
| `MessageServiceImpl` | `conversation_service.py` + `repositories.py` | 分页查询消息 |
| `ChatServiceImpl` | `chat_service.py` | 聊天时保存消息 |

## 本课新增的一个重要保护

查消息前先确认：

```text
这个 conversationId 是否属于当前 userId
```

这对应 Java 里的这段逻辑：

```java
.eq(Conversation::getId, conversationId)
.eq(Conversation::getUserId, userId)
```

Python 里放在：

```python
def get_conversation(db: Session, user_id: str, conversation_id: str):
    return db.scalar(
        select(models.Conversation).where(
            models.Conversation.id == conversation_id,
            models.Conversation.user_id == user_id,
        )
    )
```

## 聊天时保存两条消息

现在 `/travel/chat` 还是占位回复，但它已经会写数据库：

```text
user      用户输入
assistant 占位回复
```

这让我们先把“会话/消息存储”链路打通，后面再把 assistant 的内容换成真实大模型输出。

## 怎么自测

```powershell
python scripts/check_message_flow.py
```

成功时会看到：

```text
Conversation: ...
Stream chunks: 2
Saved messages: 2
```

这说明：注册、登录、创建会话、聊天写库、分页读消息都连起来了。
