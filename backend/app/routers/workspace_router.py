from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.repositories import WorkspaceRepository
from app.schemas.common import APIResponse
from app.schemas.workspace import (
    CreateWorkspaceRequest,
    UpdateWorkspaceRequest,
    WorkspaceResponse,
)
from app.services import WorkspaceService

router = APIRouter(
    prefix="/workspaces",
    tags=["Workspaces"],
)


def get_workspace_service(
    db: Session = Depends(get_db),
) -> WorkspaceService:
    repository = WorkspaceRepository(db)
    return WorkspaceService(repository)


@router.post(
    "",
    response_model=APIResponse[WorkspaceResponse],
    status_code=status.HTTP_201_CREATED,
)
def create_workspace(
    request: CreateWorkspaceRequest,
    service: WorkspaceService = Depends(get_workspace_service),
):
    workspace = service.create_workspace(request)

    return APIResponse(
        success=True,
        message="Workspace created successfully.",
        data=WorkspaceResponse.model_validate(workspace),
    )


@router.get(
    "",
    response_model=APIResponse[list[WorkspaceResponse]],
)
def get_all_workspaces(
    service: WorkspaceService = Depends(get_workspace_service),
):
    workspaces = service.get_all_workspaces()

    return APIResponse(
        success=True,
        message="Workspaces retrieved successfully.",
        data=[
            WorkspaceResponse.model_validate(workspace)
            for workspace in workspaces
        ],
    )


@router.get(
    "/{workspace_id}",
    response_model=APIResponse[WorkspaceResponse],
)
def get_workspace(
    workspace_id: UUID,
    service: WorkspaceService = Depends(get_workspace_service),
):
    workspace = service.get_workspace(workspace_id)

    return APIResponse(
        success=True,
        message="Workspace retrieved successfully.",
        data=WorkspaceResponse.model_validate(workspace),
    )


@router.put(
    "/{workspace_id}",
    response_model=APIResponse[WorkspaceResponse],
)
def update_workspace(
    workspace_id: UUID,
    request: UpdateWorkspaceRequest,
    service: WorkspaceService = Depends(get_workspace_service),
):
    workspace = service.update_workspace(
        workspace_id,
        request,
    )

    return APIResponse(
        success=True,
        message="Workspace updated successfully.",
        data=WorkspaceResponse.model_validate(workspace),
    )


@router.delete(
    "/{workspace_id}",
    response_model=APIResponse[None],
)
def delete_workspace(
    workspace_id: UUID,
    service: WorkspaceService = Depends(get_workspace_service),
):
    service.delete_workspace(workspace_id)

    return APIResponse(
        success=True,
        message="Workspace deleted successfully.",
        data=None,
    )