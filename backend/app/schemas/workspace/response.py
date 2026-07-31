import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.core.constants import WorkspaceStatus


class WorkspaceResponse(BaseModel):
    id: uuid.UUID
    name: str
    description: str | None
    knowledge_base_version: int
    status: WorkspaceStatus
    last_indexed_at: datetime | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)