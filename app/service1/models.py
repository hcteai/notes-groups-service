"""SQLAlchemy mappings for notes, groups, and their membership relation."""

from __future__ import annotations

from typing import List

from sqlalchemy import Column, ForeignKey, Integer, String, Table, Text, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


group_notes = Table(
    "group_notes",
    Base.metadata,
    Column(
        "group_id",
        ForeignKey("groups.id", ondelete="CASCADE"),
        primary_key=True,
    ),
    Column(
        "note_id",
        ForeignKey("notes.id", ondelete="CASCADE"),
        primary_key=True,
    ),
)


class Note(Base):
    __tablename__ = "notes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(Text, nullable=False)
    content: Mapped[str] = mapped_column(
        Text, nullable=False, default="", server_default=text("''")
    )
    views: Mapped[int] = mapped_column(
        Integer, nullable=False, default=0, server_default=text("0")
    )
    groups: Mapped[List["Group"]] = relationship(
        secondary=group_notes,
        back_populates="notes",
        passive_deletes=True,
    )

    def __init__(
        self, note_id: int | None, title: str, content: str = ""
    ) -> None:
        if note_id is not None:
            self.id = note_id
        self.title = title
        self.content = content
        self.views = 0

    def add_view(self) -> None:
        self.views += 1

    def __repr__(self) -> str:
        return f"Note(id={self.id}, title={self.title!r}, views={self.views})"


class Group(Base):
    __tablename__ = "groups"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    notes: Mapped[List[Note]] = relationship(
        secondary=group_notes,
        back_populates="groups",
        passive_deletes=True,
        lazy="selectin",
    )

    def __init__(self, group_id: int | None, name: str) -> None:
        if group_id is not None:
            self.id = group_id
        self.name = name
        self.notes = []

    def has_note(self, note_id: int) -> bool:
        return note_id in self.note_ids

    @property
    def note_ids(self) -> set[int]:
        return {note.id for note in self.notes}

    def __repr__(self) -> str:
        return f"Group(id={self.id}, name={self.name!r}, notes={sorted(self.note_ids)})"
