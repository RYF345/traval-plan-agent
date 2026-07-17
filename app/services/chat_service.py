from collections.abc import AsyncIterator

from sqlalchemy.orm import Session

from app import repositories
from app.chat_pipeline import travel_chat_pipeline


async def stream_chat(
    db: Session,
    user_id: str,
    session_id: str,
    prompt: str,
) -> AsyncIterator[str]:
    conversation = repositories.get_conversation(db, user_id, session_id)
    if not conversation:
        yield "Conversation does not exist. Please create one first.\n"
        return

    repositories.add_message(db, session_id, "user", prompt)
    state = travel_chat_pipeline.run(session_id, prompt)
    repositories.add_message(db, session_id, "assistant", state.output)

    yield state.output


async def normal_stream_chat(session_id: str, prompt: str) -> AsyncIterator[str]:
    yield f"Normal chat test: {prompt}\n"
