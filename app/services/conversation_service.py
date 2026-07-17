from sqlalchemy.orm import Session

from app.schemas import ConversationListResp, Message
from app import repositories


class ConversationService:
    def list_by_user(self, db: Session, user_id: str) -> list[ConversationListResp]:
        conversations = repositories.list_conversations(db, user_id)
        return [ConversationListResp(id=item.id, title=item.title) for item in conversations]

    def create(self, db: Session, user_id: str) -> ConversationListResp:
        conversation = repositories.add_conversation(db, user_id)
        return ConversationListResp(id=conversation.id, title=conversation.title)

    def page_messages(
        self,
        db: Session,
        user_id: str,
        conversation_id: str,
        page: int,
        size: int,
    ) -> dict:
        result = repositories.page_messages(db, user_id, conversation_id, page, size)
        result["records"] = [
            Message(
                id=item.id,
                conversationId=item.conversation_id,
                role=item.role,
                content=item.content,
            )
            for item in result["records"]
        ]
        return result


conversation_service = ConversationService()
