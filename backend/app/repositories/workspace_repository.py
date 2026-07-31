from uuid import UUID

from sqlalchemy.orm import Session

from app.models import Workspace


class WorkspaceRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, workspace: Workspace) -> Workspace:
        self.db.add(workspace)
        self.db.commit()
        self.db.refresh(workspace)
        return workspace

    def get_by_id(self, workspace_id: UUID) -> Workspace | None:
        return (
            self.db.query(Workspace)
            .filter(Workspace.id == workspace_id)
            .first()
        )

    def get_by_name(self, name: str) -> Workspace | None:
        return (
            self.db.query(Workspace)
            .filter(Workspace.name == name)
            .first()
        )

    def get_all(self) -> list[Workspace]:
        return (
            self.db.query(Workspace)
            .order_by(Workspace.created_at.desc())
            .all()
        )

    def update(self, workspace: Workspace) -> Workspace:
        self.db.commit()
        self.db.refresh(workspace)
        return workspace

    def delete(self, workspace: Workspace) -> None:
        self.db.delete(workspace)
        self.db.commit()