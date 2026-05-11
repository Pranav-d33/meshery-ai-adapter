import yaml
from fastapi import FastAPI
from api.routes import router

app = FastAPI(
    title="Meshery AI Adapter POC",
    description="Python POC for Meshery AI Adapter",
    version="0.1.0",
)

app.include_router(router, prefix="/api/v1")

if __name__ == "__main__":
    with open("config.yaml", "r", encoding="utf-8") as handle:
        config = yaml.safe_load(handle)

    import uvicorn

    uvicorn.run(
        "main:app",
        host=config["server"]["host"],
        port=config["server"]["port"],
        reload=True,
        log_level=config["server"]["log_level"],
    )
