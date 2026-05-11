import json
import re
from abc import ABC, abstractmethod
from typing import Any, Dict

from models.meshery_design import DesignEnvelope, DesignFile


class BaseProvider(ABC):
    @abstractmethod
    def complete(self, system_prompt: str, user_message: str) -> str:
        pass

    @abstractmethod
    def health_check(self) -> bool:
        pass

    def parse_design(self, raw_response: str) -> DesignEnvelope:
        payload = self._extract_json(raw_response)

        if "designFile" in payload:
            envelope = DesignEnvelope(**payload)
        else:
            # Accept a bare designFile for convenience, but wrap it.
            design_file = DesignFile(**payload)
            envelope = DesignEnvelope(designFile=design_file)

        if envelope.designFile.schemaVersion != "designs.meshery.io/v1beta1":
            raise ValueError("schemaVersion must be designs.meshery.io/v1beta1")

        return envelope

    def _extract_json(self, raw_response: str) -> Dict[str, Any]:
        try:
            return json.loads(raw_response)
        except json.JSONDecodeError:
            pass

        json_match = re.search(r"\{.*\}", raw_response, re.DOTALL)
        if not json_match:
            raise ValueError("No JSON found in LLM response")

        return json.loads(json_match.group(0))
