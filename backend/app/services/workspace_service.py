from uuid import UUID

from app.core.exceptions import (
    WorkspaceAlreadyExistsException,
    WorkspaceNotFoundException,
)
from app.core.logging import app_logger
from app.models import Workspace
from app.repositories import WorkspaceRepository
from app.schemas.workspace import (
    CreateWorkspaceRequest,
    UpdateWorkspaceRequest,
)


class WorkspaceService:
    def __init__(self, repository: WorkspaceRepository):
        self.repository = repository

    def create_workspace(
        self,
        request: CreateWorkspaceRequest,
    ) -> Workspace:

        app_logger.info(
            f"Creating workspace: '{request.name}'"
        )

        existing_workspace = self.repository.get_by_name(request.name)

        if existing_workspace:
            app_logger.warning(
                f"Workspace already exists: '{request.name}'"
            )
            raise WorkspaceAlreadyExistsException(request.name)

        workspace = Workspace(
            name=request.name,
            description=request.description,
        )

        workspace = self.repository.create(workspace)

        app_logger.info(
            f"Workspace created successfully: {workspace.id}"
        )

        return workspace

    def get_workspace(
        self,
        workspace_id: UUID,
    ) -> Workspace:

        app_logger.info(
            f"Fetching workspace: {workspace_id}"
        )

        workspace = self.repository.get_by_id(workspace_id)

        if workspace is None:
            app_logger.warning(
                f"Workspace not found: {workspace_id}"
            )
            raise WorkspaceNotFoundException(workspace_id)

        return workspace

    def get_all_workspaces(self) -> list[Workspace]:
        app_logger.info("Fetching all workspaces")

        return self.repository.get_all()

    def update_workspace(
        self,
        workspace_id: UUID,
        request: UpdateWorkspaceRequest,
    ) -> Workspace:

        workspace = self.get_workspace(workspace_id)

        if request.name is not None:

            existing_workspace = self.repository.get_by_name(request.name)

            if (
                existing_workspace is not None
                and existing_workspace.id != workspace.id
            ):
                app_logger.warning(
                    f"Workspace name already exists: '{request.name}'"
                )
                raise WorkspaceAlreadyExistsException(request.name)

            workspace.name = request.name

        if request.description is not None:
            workspace.description = request.description

        workspace = self.repository.update(workspace)

        app_logger.info(
            f"Workspace updated successfully: {workspace.id}"
        )

        return workspace

    def delete_workspace(
        self,
        workspace_id: UUID,
    ) -> None:

        workspace = self.get_workspace(workspace_id)

        app_logger.info(
            f"Deleting workspace: {workspace.id}"
        )

        self.repository.delete(workspace)

        app_logger.info(
            f"Workspace deleted successfully: {workspace.id}"
        )