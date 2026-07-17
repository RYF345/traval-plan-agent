from dataclasses import dataclass

from app.llm_client import llm_client


@dataclass
class ChatState:
    session_id: str
    prompt: str
    requirements: dict[str, str]
    output: str


class TravelChatPipeline:
    def run(self, session_id: str, prompt: str) -> ChatState:
        requirements = self.extract_requirements(prompt)
        output = self.generate_reply(requirements)
        return ChatState(
            session_id=session_id,
            prompt=prompt,
            requirements=requirements,
            output=output,
        )

    def extract_requirements(self, prompt: str) -> dict[str, str]:
        return {
            "raw_prompt": prompt,
            "stage": "placeholder_requirement_extraction",
        }

    def generate_reply(self, requirements: dict[str, str]) -> str:
        prompt = requirements["raw_prompt"]
        return llm_client.chat(prompt)


travel_chat_pipeline = TravelChatPipeline()
