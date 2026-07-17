import json
from urllib import request
from urllib.error import HTTPError, URLError

from app.config import get_settings


SYSTEM_PROMPT = (
    "你是知行旅行助手。请用中文回答，语气清晰、实用。"
    "如果用户在规划旅行，请优先提炼目的地、天数、交通、住宿、饮食和偏好。"
)


class OpenAICompatibleClient:
    def __init__(self):
        self.settings = get_settings()

    @property
    def enabled(self) -> bool:
        api_key = self.settings.llm_api_key.strip()
        return bool(api_key) and not api_key.startswith("your_")

    def chat(self, prompt: str) -> str:
        if not self.enabled:
            return self._fallback(prompt)

        payload = {
            "model": self.settings.llm_model,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
        }
        data = json.dumps(payload).encode("utf-8")
        http_request = request.Request(
            f"{self.settings.llm_base_url}/chat/completions",
            data=data,
            headers={
                "Authorization": f"Bearer {self.settings.llm_api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )

        try:
            with request.urlopen(http_request, timeout=60) as response:
                body = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="ignore")
            return f"{self.settings.llm_provider} 调用失败：HTTP {exc.code} {detail}"
        except URLError as exc:
            return f"{self.settings.llm_provider} 调用失败：{exc.reason}"

        return body["choices"][0]["message"]["content"]

    def _fallback(self, prompt: str) -> str:
        return (
            "收到你的旅行需求："
            f"{prompt}\n"
            "当前还没有配置 LLM_API_KEY，所以这里先使用本地占位回复。"
            "配置模型 API 后，这一步会改为真实模型回答。"
        )


llm_client = OpenAICompatibleClient()
