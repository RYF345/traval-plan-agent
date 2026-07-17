import asyncio
from pathlib import Path
import sys
from uuid import uuid4

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.database import SessionLocal
from app.schemas import LoginRequest, RegisterRequest
from app.services.chat_service import stream_chat
from app.services.conversation_service import conversation_service
from app.services.user_service import user_service
from app.security import read_user_id_from_token


async def main() -> None:
    email = f"message-{uuid4().hex[:8]}@example.com"
    password = "Passw0rd!"

    with SessionLocal() as db:
        user_service.register(
            db,
            RegisterRequest(username="message_user", email=email, password=password),
        )
        user_info = user_service.login(db, LoginRequest(email=email, password=password))
        user_id = read_user_id_from_token(user_info.token)
        if not user_id:
            raise RuntimeError("Token 解析失败")

        conversation = conversation_service.create(db, user_id)
        chunks = [
            chunk
            async for chunk in stream_chat(
                db,
                user_id,
                conversation.id,
                "Plan a two-day Shenzhen trip",
            )
        ]
        messages = conversation_service.page_messages(db, user_id, conversation.id, 1, 50)

    print(f"Conversation: {conversation.id}")
    print(f"Stream chunks: {len(chunks)}")
    print(f"Saved messages: {messages['total']}")


if __name__ == "__main__":
    asyncio.run(main())
