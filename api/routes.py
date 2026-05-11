from fastapi import APIRouter, HTTPException

from models.request import ChatRequest
from models.response import ChatResponse
from prompts.system_prompt import build_system_prompt, build_user_message
from providers.factory import get_provider

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    try:
        provider = get_provider()
        system_prompt = build_system_prompt()
        user_message = build_user_message(request.message)

        raw_response = provider.complete(system_prompt, user_message)
        design = provider.parse_design(raw_response)

        return ChatResponse(
            design=design,
            provider=provider.__class__.__name__,
            rawResponse=raw_response if request.debug else None,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=f"Failed to parse design: {exc}")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.get("/health")
async def health() -> dict:
    provider = get_provider()
    return {
        "status": "ok" if provider.health_check() else "degraded",
        "provider": provider.__class__.__name__,
    }
