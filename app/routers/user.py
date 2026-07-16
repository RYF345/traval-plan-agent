from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import current_user_id
from app.database import get_db
from app.schemas import ApiResult, LoginRequest, RegisterRequest, UserInfo
from app.services.user_service import user_service


router = APIRouter()


@router.post("/register", response_model=ApiResult[str])
def register(request: RegisterRequest, db: Session = Depends(get_db)):
    user_service.register(db, request)
    return ApiResult.ok("注册成功")


@router.post("/login", response_model=ApiResult[UserInfo])
def login(request: LoginRequest, db: Session = Depends(get_db)):
    user_info = user_service.login(db, request)
    return ApiResult.ok(user_info)


@router.post("/logout", response_model=ApiResult[str])
def logout(user_id: str = Depends(current_user_id)):
    user_service.logout(user_id)
    return ApiResult.ok("退出成功")
