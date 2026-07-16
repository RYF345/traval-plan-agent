from collections.abc import AsyncIterator


async def stream_chat(user_id: str, session_id: str, prompt: str) -> AsyncIterator[str]:
    yield f"收到你的旅行问题：{prompt}\n"
    yield "下一步会把这里接到真实的大模型、RAG 和旅行规划 Agent。\n"


async def normal_stream_chat(session_id: str, prompt: str) -> AsyncIterator[str]:
    yield f"普通对话测试：{prompt}\n"
