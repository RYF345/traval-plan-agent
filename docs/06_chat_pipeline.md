# 第 6 课：聊天流程骨架

这一课对应原 Java 项目里的 `ChatServiceImpl`。

Java 版核心流程是：

```text
确认会话存在
保存用户消息
调用 RequirementAgent
保存助手输出
保存 latest_plan
```

Python 版这一课先迁移流程形状：

```text
确认会话存在
保存用户消息
运行 TravelChatPipeline
保存助手输出
流式返回输出
```

## 为什么先做骨架

不要一上来就把大模型、RAG、Agent、Redis、数据库全揉在一个函数里。先把流程拆开，后面替换其中一步时才不会牵一发动全身。

## 关键代码 1：状态对象

文件：`app/chat_pipeline.py`

```python
@dataclass
class ChatState:
    session_id: str
    prompt: str
    requirements: dict[str, str]
    output: str
```

这对应 Java 里 `RequirementAgent.executeState(...)` 返回的状态。现在先用很小的对象表示。

## 关键代码 2：流水线

文件：`app/chat_pipeline.py`

```python
class TravelChatPipeline:
    def run(self, session_id: str, prompt: str) -> ChatState:
        requirements = self.extract_requirements(prompt)
        output = self.generate_reply(requirements)
        return ChatState(...)
```

现在 `extract_requirements` 和 `generate_reply` 都是占位实现。下一课会把其中一个替换成真实逻辑。

## 关键代码 3：服务层只负责编排

文件：`app/services/chat_service.py`

```python
repositories.add_message(db, session_id, "user", prompt)
state = travel_chat_pipeline.run(session_id, prompt)
repositories.add_message(db, session_id, "assistant", state.output)
yield state.output
```

服务层不直接关心“怎么抽需求、怎么生成回复”，它只负责把数据库和流水线串起来。

## 自测

```powershell
python scripts/check_message_flow.py
```

看到：

```text
Saved messages: 2
```

说明用户消息和助手消息都落库了。
