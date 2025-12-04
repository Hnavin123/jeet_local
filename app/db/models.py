from sqlalchemy import Column, String, Text, Boolean, Integer, TIMESTAMP, text, JSON, Numeric
from sqlalchemy.dialects.postgresql import UUID
from app.db.db_connection import Base

class VideoDetails(Base):
    __tablename__ = "video_details"

    vid = Column(UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()"))
    url = Column(Text)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    duration = Column(Integer)
    
    # Default/Primary Language
    transcript = Column(Text)
    summary = Column(Text)
    key_concepts = Column(JSON)

    # Flags
    is_approve = Column(Boolean, default=False)
    ad_available = Column(Boolean, default=False)

    created_at = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))
    updated_at = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))

    # Hindi
    mcq_hi_in = Column(JSON)
    summary_hi_in = Column(Text)
    transcript_hi_in = Column(Text)

    # English
    mcq_en_in = Column(JSON)
    summary_en_in = Column(Text)
    transcript_en_in = Column(Text)

    # Hinglish
    mcq_hi_latn_in = Column(JSON)
    summary_hi_latn_in = Column(Text)
    transcript_hi_latn_in = Column(Text)

    # Marathi
    mcq_mr_in = Column(JSON)
    summary_mr_in = Column(Text)
    transcript_mr_in = Column(Text)

    # Telugu
    mcq_te_in = Column(JSON)
    summary_te_in = Column(Text)
    transcript_te_in = Column(Text)

    confidence_score = Column(Numeric(5,4))
