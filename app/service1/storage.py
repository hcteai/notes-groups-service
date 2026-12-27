"""Backward-compatible names for the in-memory CRUD implementations."""

from ..crud.group_crud import GroupCRUD
from ..crud.note_crud import NoteCRUD


class NoteStorage(NoteCRUD):
    pass


class GroupStorage(GroupCRUD):
    pass
