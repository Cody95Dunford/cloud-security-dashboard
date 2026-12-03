from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


Severity = Literal["Critical", "High", "Medium", "Low"]

FindingStatus = Literal["Open", "In Progress", "Resolved"]


class FindingCreate(BaseModel):
    title: str = Field(min_length=3, max_length=150)
    description: str | None = None
    affected_asset: str = Field(min_length=1, max_length=150)
    severity: Severity
    status: FindingStatus = "Open"


class FindingUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=150)
    description: str | None = None
    affected_asset: str | None = Field(default=None, min_length=1, max_length=150)
    severity: Severity | None = None
    status: FindingStatus | None = None


class FindingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    affected_asset: str
    severity: str
    status: str
    created_at: datetime