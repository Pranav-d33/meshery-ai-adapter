import json

from providers.base import BaseProvider


class DummyProvider(BaseProvider):
    def complete(self, system_prompt: str, user_message: str) -> str:
        return ""

    def health_check(self) -> bool:
        return True


def _sample_design() -> dict:
    return {
        "id": "00000000-0000-0000-0000-000000000000",
        "name": "sample",
        "schemaVersion": "designs.meshery.io/v1beta1",
        "version": "0.0.1",
        "metadata": {},
        "components": [
            {
                "id": "11111111-1111-1111-1111-111111111111",
                "schemaVersion": "components.meshery.io/v1beta1",
                "version": "v1.0.0",
                "displayName": "service-sample",
                "description": "",
                "format": "JSON",
                "modelReference": {
                    "version": "v1.0.0",
                    "name": "kubernetes",
                    "displayName": "Kubernetes",
                    "id": "00000000-0000-0000-0000-000000000000",
                    "registrant": {"kind": "github"},
                    "model": {"version": "v1.35.0"},
                },
                "styles": {"position": {"x": 400, "y": 300}},
                "capabilities": None,
                "status": "enabled",
                "metadata": {
                    "configurationUISchema": "",
                    "genealogy": "",
                    "instanceDetails": None,
                    "isAnnotation": False,
                    "isNamespaced": True,
                    "published": False,
                },
                "configuration": {"metadata": {"namespace": "default"}, "spec": {}},
                "component": {"version": "v1", "kind": "Service", "schema": ""},
            }
        ],
        "relationships": [],
    }


def test_parse_design_with_wrapper() -> None:
    provider = DummyProvider()
    payload = {"designFile": _sample_design()}
    raw = json.dumps(payload)

    design = provider.parse_design(raw)
    assert design.designFile.schemaVersion == "designs.meshery.io/v1beta1"
    assert design.designFile.components[0].component.kind == "Service"


def test_parse_design_bare_design_file() -> None:
    provider = DummyProvider()
    raw = json.dumps(_sample_design())

    design = provider.parse_design(raw)
    assert design.designFile.name == "sample"
