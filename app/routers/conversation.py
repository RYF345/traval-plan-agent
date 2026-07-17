from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.dependencies import current_user_id
from app.database import get_db
from app.schemas import ApiResult, ConversationListResp
from app.services.conversation_service import conversation_service


router = APIRouter()


@router.get("/list", response_model=ApiResult[list[ConversationListResp]])
def list_conversations(
    user_id: str = Depends(current_user_id),
    db: Session = Depends(get_db),
):
    return ApiResult.ok(conversation_service.list_by_user(db, user_id))


@router.post("/create", response_model=ApiResult[ConversationListResp])
def create_conversation(
    user_id: str = Depends(current_user_id),
    db: Session = Depends(get_db),
):
    return ApiResult.ok(conversation_service.create(db, user_id))


@router.get("/messages", response_model=ApiResult[dict])
def list_messages(
    conversationId: str,
    page: int = Query(default=1, ge=1),
    size: int = Query(default=50, ge=1, le=200),
    user_id: str = Depends(current_user_id),
    db: Session = Depends(get_db),
):
    return ApiResult.ok(
        conversation_service.page_messages(db, user_id, conversationId, page, size)
    )
