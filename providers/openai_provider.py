from openai import OpenAI

from providers.base import BaseProvider


class OpenAIProvider(BaseProvider):
    def __init__(self, config: dict):
        self.client = OpenAI(api_key=config.get("api_key"))
        self.model = config["model"]
        self.temperature = config.get("temperature", 0.2)
        self.max_tokens = config.get("max_tokens", 2000)

    def complete(self, system_prompt: str, user_message: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            temperature=self.temperature,
            max_tokens=self.max_tokens,
            response_format={"type": "json_object"},
        )
        return response.choices[0].message.content

    def health_check(self) -> bool:
        try:
            self.client.models.list()
            return True
        except Exception:
            return False
