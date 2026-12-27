"""Database persistence operations for notes."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy import select

from ..service1.database import session_scope
from ..service1.models import Note


class NoteCRUD:
    """Persist notes without applying application-level validation."""

    def create(self, title: str, content: str = "") -> Note:
        with session_scope() as session:
            note = Note(None, title, content)
            session.add(note)
            session.flush()
            return note

    add = create

    def get(self, note_id: int) -> Optional[Note]:
        with session_scope() as session:
            return session.get(Note, note_id)

    def get_all(self) -> List[Note]:
        with session_scope() as session:
            return list(session.scalars(select(Note).order_by(Note.id)))

    def update(self, note_id: int, title: str, content: str) -> Optional[Note]:
        with session_scope() as session:
            note = session.get(Note, note_id)
            if note is None:
                return None
            note.title = title
            note.content = content
            session.flush()
            return note

    def increment_views(self, note_id: int) -> Optional[Note]:
        with session_scope() as session:
            note = session.get(Note, note_id)
            if note is None:
                return None
            note.add_view()
            session.flush()
            return note

    def delete(self, note_id: int) -> bool:
        with session_scope() as session:
            note = session.get(Note, note_id)
            if note is None:
                return False
            session.delete(note)
            return True

