from pathlib import Path
import sys
from uuid import uuid4

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.database import SessionLocal
from app.schemas import LoginRequest, RegisterRequest
from app.services.conversation_service import conversation_service
from app.services.user_service import user_service
from app.security import read_user_id_from_token


def main() -> None:
    email = f"lesson-{uuid4().hex[:8]}@example.com"
    password = "Passw0rd!"

    with SessionLocal() as db:
        user_service.register(
            db,
            RegisterRequest(username="lesson_user", email=email, password=password),
        )
        user_info = user_service.login(db, LoginRequest(email=email, password=password))
        user_id = read_user_id_from_token(user_info.token)
        if not user_id:
            raise RuntimeError("Token 解析失败")

        conversation = conversation_service.create(db, user_id)

    print(f"Registered: {email}")
    print(f"JWT user id: {user_id}")
    print(f"Conversation created: {conversation.id}")


if __name__ == "__main__":
    main()
