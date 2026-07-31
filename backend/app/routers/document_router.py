from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.document import Document
from app.repositories.document_repository import DocumentRepository
from app.schemas.document import (
    DocumentResponse,
    UpdateDocumentRequest,
)
from app.services.document_service import DocumentService
from app.repositories.workspace_repository import WorkspaceRepository
from app.services.storage_service import StorageService

from fastapi import UploadFile

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)


def get_document_service(
    db: Session = Depends(get_db),
) -> DocumentService:

    document_repository = DocumentRepository(db)
    workspace_repository = WorkspaceRepository(db)
    storage_service = StorageService()

    return DocumentService(
        document_repository=document_repository,
        workspace_repository=workspace_repository,
        storage_service=storage_service,
    )



@router.get(
    "/",
    response_model=list[DocumentResponse],
)
def get_documents(
    service: DocumentService = Depends(get_document_service),
):
    return service.get_documents()




@router.get(
    "/{document_id}",
    response_model=DocumentResponse,
)
def get_document(
    document_id: UUID,
    service: DocumentService = Depends(get_document_service),
):
    document = service.get_document(document_id)

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found.",
        )

    return document




@router.get(
    "/workspace/{workspace_id}",
    response_model=list[DocumentResponse],
)
def get_workspace_documents(
    workspace_id: UUID,
    service: DocumentService = Depends(get_document_service),
):
    return service.get_workspace_documents(workspace_id)




@router.put(
    "/{document_id}",
    response_model=DocumentResponse,
)
def update_document(
    document_id: UUID,
    request: UpdateDocumentRequest,
    service: DocumentService = Depends(get_document_service),
):
    document = service.get_document(document_id)

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found.",
        )

    document.original_filename = request.original_filename

    return service.update_document(document)





@router.delete(
    "/{document_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_document(
    document_id: UUID,
    service: DocumentService = Depends(get_document_service),
):
    document = service.get_document(document_id)

    if document is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found.",
        )

    service.delete_document(document)




@router.post(
    "/upload",
    response_model=DocumentResponse,
    status_code=status.HTTP_201_CREATED,
)
async def upload_document(
    workspace_id: UUID,
    file: UploadFile,
    service: DocumentService = Depends(get_document_service),
):
    return await service.upload_document(
        workspace_id,
        file,
    )