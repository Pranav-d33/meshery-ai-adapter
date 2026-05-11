# Meshery AI Adapter POC (Python)

This is a Python reference POC that converts natural language intent into Meshery design JSON using the real design schema shape (designFile wrapper, schemaVersion v1beta1).

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

uvicorn main:app --reload --host 0.0.0.0 --port 8080
```

## Example request

```bash
curl -X POST http://localhost:8080/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Deploy a highly available Nginx web server with a Service",
    "debug": true
  }'
```

## Notes

- Output uses `designFile` wrapper and `schemaVersion: designs.meshery.io/v1beta1`.
- Component shape matches Meshery design fixtures (component.kind, component.version, modelReference).
- Meshmodel registry lookups and deploy integration are intentionally skipped for this POC.
