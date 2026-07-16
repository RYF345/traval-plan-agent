from typing import Generic, TypeVar

from pydantic import AliasChoices, BaseModel, Field


T = TypeVar("T")


class ApiResult(BaseModel, Generic[T]):
    success: bool
    errCode: int | None = None
    errMsg: str | None = None
    data: T | None = None

    @classmethod
    def ok(cls, data: T | None = None):
        return cls(success=True, data=data)

    @classmethod
    def fail(cls, code: int, message: str):
        return cls(success=False, errCode=code, errMsg=message)


class RegisterRequest(BaseModel):
    username: str = Field(min_length=1)
    email: str = Field(min_length=1)
    password: str = Field(min_length=1)


class LoginRequest(BaseModel):
    email: str = Field(min_length=1)
    password: str = Field(min_length=1)


class UserInfo(BaseModel):
    id: str
    username: str
    email: str
    preferences: str | None = None
    token: str


class ChatRequest(BaseModel):
    sessionId: str = Field(min_length=1)
    prompt: str = Field(min_length=1, validation_alias=AliasChoices("prompt", "message"))


class ConversationListResp(BaseModel):
    id: str
    title: str


class Message(BaseModel):
    id: str
    conversationId: str
    role: str
    content: str
