from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app import models


def get_user_by_email(db: Session, email: str) -> models.User | None:
    return db.scalar(select(models.User).where(models.User.email == email))


def add_user(db: Session, username: str, email: str, password: str) -> models.User:
    user = models.User(username=username, email=email, password=password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def list_conversations(db: Session, user_id: str) -> list[models.Conversation]:
    statement = (
        select(models.Conversation)
        .where(models.Conversation.user_id == user_id)
        .order_by(models.Conversation.created_at.desc())
    )
    return list(db.scalars(statement))


def add_conversation(db: Session, user_id: str, title: str = "新会话") -> models.Conversation:
    conversation = models.Conversation(user_id=user_id, title=title)
    db.add(conversation)
    db.commit()
    db.refresh(conversation)
    return conversation


def get_conversation(db: Session, user_id: str, conversation_id: str) -> models.Conversation | None:
    return db.scalar(
        select(models.Conversation).where(
            models.Conversation.id == conversation_id,
            models.Conversation.user_id == user_id,
        )
    )


def add_message(
    db: Session,
    conversation_id: str,
    role: str,
    content: str,
) -> models.Message:
    message = models.Message(
        conversation_id=conversation_id,
        role=role,
        content=content,
    )
    db.add(message)
    db.commit()
    db.refresh(message)
    return message


def page_messages(db: Session, user_id: str, conversation_id: str, page: int, size: int) -> dict:
    conversation = get_conversation(db, user_id, conversation_id)
    if not conversation:
        raise ValueError("会话不存在")

    total = db.scalar(
        select(func.count())
        .select_from(models.Message)
        .where(models.Message.conversation_id == conversation_id)
    )
    statement = (
        select(models.Message)
        .where(models.Message.conversation_id == conversation_id)
        .order_by(models.Message.created_at.asc())
        .offset(max(page - 1, 0) * size)
        .limit(size)
    )
    return {"records": list(db.scalars(statement)), "current": page, "size": size, "total": total}
