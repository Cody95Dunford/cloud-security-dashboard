from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

from app.database import Base


class Finding(Base):
    __tablename__ = "findings"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    affected_asset = Column(String(150), nullable=False)
    severity = Column(String(20), nullable=False)
    status = Column(String(30), default="Open", nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)