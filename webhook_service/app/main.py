from fastapi import FastAPI, status
from .routers.api_v1 import router as api_v1_router
from .routers.health import router as health_router
import uvicorn

app = FastAPI(
    title="GitGuru Webhook Service",
    description="Microservice for handling GitHub Webhooks",
    version="0.1.0"
)

app.include_router(api_v1_router)
app.include_router(health_router)


@app.get("/", status_code=status.HTTP_200_OK)
async def get_root():
    return {"message": "GitGuru Webhook Service is running"}


if __name__ == '__main__':
    uvicorn.run("app.main:app", host="localhost", port=8000)
