class ForgeSpaceException(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


# ==========================
# Workspace Exceptions
# ==========================

class WorkspaceNotFoundException(ForgeSpaceException):
    pass


class WorkspaceAlreadyExistsException(ForgeSpaceException):
    pass


# ==========================
# Document Exceptions
# ==========================

class DocumentNotFoundException(ForgeSpaceException):
    pass


class DuplicateDocumentException(ForgeSpaceException):
    pass


# ==========================
# File Validation Exceptions
# ==========================

class InvalidFileTypeException(ForgeSpaceException):
    pass


class FileTooLargeException(ForgeSpaceException):
    pass


# ==========================
# Storage Exceptions
# ==========================

class StorageException(ForgeSpaceException):
    pass


class FileSaveException(StorageException):
    pass


class FileDeleteException(StorageException):
    pass