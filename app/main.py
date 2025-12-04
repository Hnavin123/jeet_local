from fastapi import FastAPI
from app.routers.video_details import router as video_router

app = FastAPI(title="Video Details API")

app.include_router(video_router)


