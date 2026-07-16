from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from app.dependencies import current_user_id
from app.schemas import ChatRequest
from app.services.chat_service import normal_stream_chat, stream_chat


router = APIRouter()


@router.post("/chat")
async def chat(request: ChatRequest, user_id: str = Depends(current_user_id)):
    return StreamingResponse(
        stream_chat(user_id, request.sessionId, request.prompt),
        media_type="text/plain",
    )


@router.post("/stream/chat")
async def stream_chat_alias(request: ChatRequest, user_id: str = Depends(current_user_id)):
    return await chat(request, user_id)


@router.post("/normal/stream")
async def normal_stream(request: ChatRequest):
    return StreamingResponse(
        normal_stream_chat(request.sessionId, request.prompt),
        media_type="text/plain",
    )
