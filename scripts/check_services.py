from pathlib import Path
import sys

from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from redis import Redis
from redis.exceptions import RedisError

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.config import get_settings


def check_mysql() -> bool:
    settings = get_settings()
    engine = create_engine(settings.mysql_url, pool_pre_ping=True)

    try:
        with engine.connect() as connection:
            version = connection.execute(text("SELECT VERSION()")).scalar_one()
            print(f"MySQL connected: {version}")
            return True
    except SQLAlchemyError as exc:
        print(f"MySQL failed: {exc}")
        return False


def check_redis() -> bool:
    settings = get_settings()
    client = Redis(
        host=settings.redis_host,
        port=settings.redis_port,
        password=settings.redis_password or None,
        db=settings.redis_db,
        decode_responses=True,
    )

    try:
        pong = client.ping()
        print(f"Redis connected: {pong}")
        return True
    except RedisError as exc:
        print(f"Redis failed: {exc}")
        return False


if __name__ == "__main__":
    mysql_ok = check_mysql()
    redis_ok = check_redis()

    if not mysql_ok or not redis_ok:
        raise SystemExit(1)
