from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.llm_client import llm_client


def main() -> None:
    if not llm_client.enabled:
        print("LLM disabled: LLM_API_KEY is empty or still a placeholder in .env")
        return

    reply = llm_client.chat("请用一句话推荐深圳两日游的安排。")
    print(reply)


if __name__ == "__main__":
    main()
