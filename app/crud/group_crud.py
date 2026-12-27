"""Database persistence operations for groups and memberships."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import selectinload

from ..service1.database import session_scope
from ..service1.models import Group, Note


class GroupCRUD:
    """Persist groups without applying application-level validation."""

    def create(self, name: str) -> Group:
        with session_scope() as session:
            group = Group(None, name)
            session.add(group)
            session.flush()
            return group

    add = create

    def get(self, group_id: int) -> Optional[Group]:
        with session_scope() as session:
            return session.scalar(
                select(Group)
                .where(Group.id == group_id)
                .options(selectinload(Group.notes))
            )

    def get_all(self) -> List[Group]:
        with session_scope() as session:
            return list(
                session.scalars(
                    select(Group)
                    .options(selectinload(Group.notes))
                    .order_by(Group.id)
                )
            )

    def update(self, group_id: int, name: str) -> Optional[Group]:
        with session_scope() as session:
            group = session.scalar(
                select(Group)
                .where(Group.id == group_id)
                .options(selectinload(Group.notes))
            )
            if group is None:
                return None
            group.name = name
            session.flush()
            return group

    def add_note(self, group_id: int, note_id: int) -> Optional[Group]:
        with session_scope() as session:
            group = session.scalar(
                select(Group)
                .where(Group.id == group_id)
                .options(selectinload(Group.notes))
            )
            note = session.get(Note, note_id)
            if group is None or note is None:
                return None
            if note not in group.notes:
                group.notes.append(note)
                session.flush()
            return group

    def remove_note(self, group_id: int, note_id: int) -> Optional[Group]:
        with session_scope() as session:
            group = session.scalar(
                select(Group)
                .where(Group.id == group_id)
                .options(selectinload(Group.notes))
            )
            if group is None:
                return None
            note = next(
                (note for note in group.notes if note.id == note_id),
                None,
            )
            if note is None:
                return None
            group.notes.remove(note)
            session.flush()
            return group

    def delete(self, group_id: int) -> bool:
        with session_scope() as session:
            group = session.get(Group, group_id)
            if group is None:
                return False
            session.delete(group)
            return True
