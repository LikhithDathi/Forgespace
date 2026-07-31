from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.exceptions import (
    ForgeSpaceException,
    WorkspaceAlreadyExistsException,
    WorkspaceNotFoundException,
    DocumentNotFoundException,
    DuplicateDocumentException,
    InvalidFileTypeException,
    FileTooLargeException,
    StorageException,
)

from app.schemas.common import APIResponse


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(WorkspaceNotFoundException)
    async def workspace_not_found_handler(
        request: Request,
        exc: WorkspaceNotFoundException,
    ):
        return JSONResponse(
            status_code=404,
            content=APIResponse(
                success=False,
                message=exc.message,
                data=None,
            ).model_dump(),
        )

    @app.exception_handler(WorkspaceAlreadyExistsException)
    async def workspace_exists_handler(
        request: Request,
        exc: WorkspaceAlreadyExistsException,
    ):
        return JSONResponse(
            status_code=409,
            content=APIResponse(
                success=False,
                message=exc.message,
                data=None,
            ).model_dump(),
        )

    @app.exception_handler(ForgeSpaceException)
    async def forge_exception_handler(
        request: Request,
        exc: ForgeSpaceException,
    ):
        return JSONResponse(
            status_code=400,
            content=APIResponse(
                success=False,
                message=exc.message,
                data=None,
            ).model_dump(),
        )


    @app.exception_handler(StorageException)
    async def storage_exception_handler(
        request: Request,
        exc: StorageException,
    ):
        return JSONResponse(
            status_code=500,
            content=APIResponse(
                success=False,
                message=exc.message,
                data=None,
            ).model_dump(),
        )