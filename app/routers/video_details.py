from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from uuid import UUID

from app.schemas.video_schema import VideoResponse
from app.controllers.video_controller import fetch_video_data
from app.db.db_connection import get_db
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/video", tags=["Video Details"])

@router.get("/details", response_model=VideoResponse)
def get_video_details(vid: UUID, language: str, db: Session = Depends(get_db)):
    """
    Fetch summary, transcript, mcq based on VID and selected language.
    """
    # logger.info(f"\n {vid} {language}\n")
    result = fetch_video_data(str(vid), language, db)
    return result
