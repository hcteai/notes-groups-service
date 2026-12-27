"""Database access objects for the application."""

from .group_crud import GroupCRUD
from .note_crud import NoteCRUD

__all__ = ["GroupCRUD", "NoteCRUD"]
