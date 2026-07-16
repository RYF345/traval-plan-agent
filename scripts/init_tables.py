from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.database import Base, engine
from app import models


def main() -> None:
    Base.metadata.create_all(bind=engine)
    print("MySQL tables ready: users, conversations, messages")


if __name__ == "__main__":
    main()
