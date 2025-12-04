from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.db.models import VideoDetails
import logging

logger = logging.getLogger(__name__)

LANGUAGE_MAP = {
    "english": {
        "summary": "summary_en_in",
        "transcript": "transcript_en_in",
        "mcq": "mcq_en_in"
    },
    "hindi": {
        "summary": "summary_hi_in",
        "transcript": "transcript_hi_in",
        "mcq": "mcq_hi_in"
    },
    "hinglish": {
        "summary": "summary_hi_latn_in",
        "transcript": "transcript_hi_latn_in",
        "mcq": "mcq_hi_latn_in"
    },
    "marathi": {
        "summary": "summary_mr_in",
        "transcript": "transcript_mr_in",
        "mcq": "mcq_mr_in"
    },
    "telugu": {
        "summary": "summary_te_in",
        "transcript": "transcript_te_in",
        "mcq": "mcq_te_in"
    }
}

def fetch_video_data(vid: str, language: str, db: Session):
    lang = language.lower()
    # logger.info(f"\nFetching data for VID: {vid} in language: {lang}\n")

    if lang not in LANGUAGE_MAP:
        raise HTTPException(
            status_code=400,
            detail={"error": "Invalid language", "allowed": list(LANGUAGE_MAP.keys())}
        )

    video = db.query(VideoDetails).filter(VideoDetails.vid == vid).first()
    logger.info(f"\nDatabase query result: {video} \n")
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    lang_fields = LANGUAGE_MAP[lang]

    return {
        "vid": video.vid,
        "title": video.title,
        "language": lang,
        "summary": getattr(video, lang_fields["summary"]),
        "transcript": getattr(video, lang_fields["transcript"]),
        "mcq": getattr(video, lang_fields["mcq"])
    }
