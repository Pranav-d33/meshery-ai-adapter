import os
from typing import Type

import yaml

from providers.anthropic_provider import AnthropicProvider
from providers.base import BaseProvider
from providers.ollama_provider import OllamaProvider
from providers.openai_provider import OpenAIProvider

PROVIDER_MAP: dict[str, Type[BaseProvider]] = {
    "openai": OpenAIProvider,
    "anthropic": AnthropicProvider,
    "ollama": OllamaProvider,
}


def _expand_env(value: str) -> str:
    if not isinstance(value, str):
        return value
    if value.startswith("${") and value.endswith("}"):
        env_name = value[2:-1]
        return os.getenv(env_name, "")
    return value


def get_provider(config_path: str = "config.yaml") -> BaseProvider:
    with open(config_path, "r", encoding="utf-8") as handle:
        config = yaml.safe_load(handle)

    active = config["provider"]["active"]
    provider_config = config["provider"][active]

    if "api_key" in provider_config:
        provider_config["api_key"] = _expand_env(provider_config["api_key"])

    if active not in PROVIDER_MAP:
        raise ValueError(
            f"Unknown provider: {active}. Must be one of {list(PROVIDER_MAP.keys())}"
        )

    return PROVIDER_MAP[active](provider_config)
