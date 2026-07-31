from pydantic import BaseModel, ConfigDict, Field


class UpdateDocumentRequest(BaseModel):
    original_filename: str = Field(
        min_length=1,
        max_length=255,
    )

    model_config = ConfigDict(
        extra="forbid",
    )