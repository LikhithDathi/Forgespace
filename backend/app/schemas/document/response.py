import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.core.constants import DocumentStatus


class DocumentResponse(BaseModel):
    id: uuid.UUID

    workspace_id: uuid.UUID

    original_filename: str

    file_extension: str

    mime_type: str

    file_size: int

    status: DocumentStatus

    chunk_count: int

    embedding_model: str | None

    last_indexed_at: datetime | None

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )