from pathlib import Path
from uuid import UUID

from fastapi import UploadFile

from app.core.exceptions import WorkspaceNotFoundException
from app.models.document import Document
from app.repositories.document_repository import DocumentRepository
from app.repositories.workspace_repository import WorkspaceRepository
from app.services.storage_service import StorageService


class DocumentService:

    def __init__(
        self,
        document_repository: DocumentRepository,
        workspace_repository: WorkspaceRepository,
        storage_service: StorageService,
    ):
        self.document_repository = document_repository
        self.workspace_repository = workspace_repository
        self.storage_service = storage_service

    def create_document(
        self,
        document: Document,
    ) -> Document:
        return self.document_repository.create(document)

    def get_document(
        self,
        document_id: UUID,
    ) -> Document | None:
        return self.document_repository.get_by_id(document_id)

    def get_documents(
        self,
    ) -> list[Document]:
        return self.document_repository.get_all()

    def get_workspace_documents(
        self,
        workspace_id: UUID,
    ) -> list[Document]:
        return self.document_repository.get_by_workspace(
            workspace_id
        )

    def update_document(
        self,
        document: Document,
    ) -> Document:
        return self.document_repository.update(document)

    def delete_document(
        self,
        document: Document,
    ) -> None:
        self.document_repository.delete(document)

    async def upload_document(
        self,
        workspace_id: UUID,
        file: UploadFile,
    ) -> Document:

        workspace = self.workspace_repository.get_by_id(
            workspace_id
        )

        if workspace is None:
            raise WorkspaceNotFoundException(
                "Workspace not found."
            )

        self.storage_service.validate_extension(
            file.filename
        )

        file_size = self.storage_service.validate_size(
            file
        )

        sha256_hash = (
            self.storage_service.calculate_sha256(
                file
            )
        )

        generated_filename = (
            self.storage_service.generate_filename(
                file.filename
            )
        )

        storage_path = self.storage_service.save_file(
            workspace_id,
            generated_filename,
            file,
        )

        document = Document(
            workspace_id=workspace_id,
            original_filename=file.filename,
            storage_path=storage_path,
            file_extension=Path(file.filename).suffix.lower(),
            mime_type=file.content_type
            or "application/octet-stream",
            file_size=file_size,
            sha256_hash=sha256_hash,
        )

        try:
            return self.document_repository.create(
                document
            )

        except Exception:

            self.storage_service.delete_file(
                storage_path
            )

            raise