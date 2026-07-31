from pydantic import BaseModel, ConfigDict, Field


class CreateWorkspaceRequest(BaseModel):
    name: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Workspace name",
    )

    description: str | None = Field(
        default=None,
        max_length=1000,
        description="Workspace description",
    )

    model_config = ConfigDict(extra="forbid")


class UpdateWorkspaceRequest(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )

    description: str | None = Field(
        default=None,
        max_length=1000,
    )

    model_config = ConfigDict(extra="forbid")