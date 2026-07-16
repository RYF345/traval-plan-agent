from fastapi import Header, HTTPException, status

from app.security import read_user_id_from_token


def current_user_id(authorization: str | None = Header(default=None)) -> str:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization 不能为空，格式是 Bearer token",
        )

    token = authorization.removeprefix("Bearer ").strip()
    user_id = read_user_id_from_token(token)
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token 无效或已过期",
        )

    return user_id
