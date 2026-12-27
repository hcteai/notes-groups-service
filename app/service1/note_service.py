"""Application rules and workflows for notes."""

from __future__ import annotations

from ..crud.note_crud import NoteCRUD


class NoteService:
    MAX_CONTENT_LENGTH = 100

    def __init__(self, note_crud: NoteCRUD) -> None:
        self._crud = note_crud

    def create_note(self, title: str, content: str = ""):
        self._check_fields(title, content)
        return self._crud.create(title.strip(), content)

    def get_all_notes(self):
        return self._crud.get_all()

    def view_note(self, note_id):
        note = self.find_note(note_id)
        viewed_note = self._crud.increment_views(note.id)
        if viewed_note is None:
            raise ValueError(f"Note {note_id} not found.")
        return viewed_note

    def edit_note(self, note_id, title=None, content=None):
        note = self.find_note(note_id)
        new_title = note.title if title is None else title
        new_content = note.content if content is None else content
        self._check_fields(new_title, new_content)
        return self._crud.update(note_id, new_title.strip(), new_content)

    def delete_note(self, note_id):
        if not self._crud.delete(note_id):
            raise ValueError(f"Note {note_id} not found.")

    def find_note(self, note_id):
        note = self._crud.get(note_id)
        if note is None:
            raise ValueError(f"Note {note_id} not found.")
        return note

    def _check_fields(self, title, content):
        if not title or not title.strip():
            raise ValueError("Title is required.")
        if len(content) > self.MAX_CONTENT_LENGTH:
            raise ValueError(
                f"Content must be at most {self.MAX_CONTENT_LENGTH} characters."
            )
