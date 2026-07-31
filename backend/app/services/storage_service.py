import hashlib
import shutil
import uuid
from pathlib import Path
from uuid import UUID

from fastapi import UploadFile

from app.core.config import settings
from app.core.exceptions import (
    FileDeleteException,
    FileSaveException,
    FileTooLargeException,
    InvalidFileTypeException,
)


class StorageService:

    def __init__(self):
        self.upload_directory = Path(settings.upload_directory)
        self.max_file_size = settings.max_upload_size_mb * 1024 * 1024

        self.allowed_extensions = {
            extension.lower()
            for extension in settings.allowed_extensions
        }

        self.upload_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

    def validate_extension(
        self,
        filename: str,
    ) -> None:

        extension = Path(filename).suffix.lower()

        if extension not in self.allowed_extensions:
            raise InvalidFileTypeException(
                f"Unsupported file type: {extension}"
            )

    def validate_size(
        self,
        file: UploadFile,
    ) -> int:

        file.file.seek(0, 2)
        size = file.file.tell()
        file.file.seek(0)

        if size > self.max_file_size:
            raise FileTooLargeException(
                "File exceeds the maximum upload size."
            )

        return size

    def calculate_sha256(
        self,
        file: UploadFile,
    ) -> str:

        sha256 = hashlib.sha256()

        file.file.seek(0)

        while chunk := file.file.read(8192):
            sha256.update(chunk)

        file.file.seek(0)

        return sha256.hexdigest()

    def generate_filename(
        self,
        filename: str,
    ) -> str:

        extension = Path(filename).suffix.lower()

        return f"{uuid.uuid4()}{extension}"

    def save_file(
        self,
        workspace_id: UUID,
        generated_filename: str,
        file: UploadFile,
    ) -> str:

        workspace_directory = (
            self.upload_directory / str(workspace_id)
        )

        workspace_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        relative_path = (
            Path(str(workspace_id))
            / generated_filename
        )

        absolute_path = (
            self.upload_directory
            / relative_path
        )

        try:
            with absolute_path.open("wb") as buffer:
                shutil.copyfileobj(
                    file.file,
                    buffer,
                )

            file.file.seek(0)

            return str(relative_path)

        except Exception as exc:
            raise FileSaveException(
                "Failed to save uploaded file."
            ) from exc

    def delete_file(
        self,
        storage_path: str,
    ) -> None:

        absolute_path = (
            self.upload_directory
            / storage_path
        )

        try:
            if absolute_path.exists():
                absolute_path.unlink()

        except Exception as exc:
            raise FileDeleteException(
                "Failed to delete file."
            ) from exc