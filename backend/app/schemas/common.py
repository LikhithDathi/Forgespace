from typing import Generic, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class APIResponse(BaseModel, Generic[T]):
    success: bool = Field(
        description="Whether the request was successful."
    )

    message: str = Field(
        description="Human-readable response message."
    )

    data: T | None = Field(
        default=None,
        description="Response payload.",
    )