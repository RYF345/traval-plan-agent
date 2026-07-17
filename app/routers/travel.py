from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import current_user_id
from app.schemas import ChatRequest
from app.services.chat_service import normal_stream_chat, stream_chat


router = APIRouter()


@router.post("/chat")
async def chat(
    request: ChatRequest,
    user_id: str = Depends(current_user_id),
    db: Session = Depends(get_db),
):
    return StreamingResponse(
        stream_chat(db, user_id, request.sessionId, request.prompt),
        media_type="text/plain",
    )


@router.post("/stream/chat")
async def stream_chat_alias(
    request: ChatRequest,
    user_id: str = Depends(current_user_id),
    db: Session = Depends(get_db),
):
    return await chat(request, user_id, db)


@router.post("/normal/stream")
async def normal_stream(request: ChatRequest):
    return StreamingResponse(
        normal_stream_chat(request.sessionId, request.prompt),
        media_type="text/plain",
    )
