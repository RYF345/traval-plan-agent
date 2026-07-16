from sqlalchemy.orm import Session

from app.schemas import LoginRequest, RegisterRequest, UserInfo
from app import repositories
from app.security import create_access_token, hash_password, verify_password


class UserService:
    def register(self, db: Session, request: RegisterRequest) -> None:
        if repositories.get_user_by_email(db, request.email):
            raise ValueError("邮箱已注册")

        repositories.add_user(
            db=db,
            username=request.username,
            email=request.email,
            password=hash_password(request.password),
        )

    def login(self, db: Session, request: LoginRequest) -> UserInfo:
        user = repositories.get_user_by_email(db, request.email)
        if not user or not verify_password(request.password, user.password):
            raise ValueError("邮箱或密码错误")

        token = create_access_token(user.id)

        return UserInfo(
            id=user.id,
            username=user.username,
            email=user.email,
            preferences=user.preferences,
            token=token,
        )

    def logout(self, user_id: str) -> None:
        return None


user_service = UserService()
