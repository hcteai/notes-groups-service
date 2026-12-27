"""Application composition root and executable smoke example."""

from .database import Base, get_engine
from . import models
from ..crud.group_crud import GroupCRUD
from ..crud.note_crud import NoteCRUD
from .group_service import GroupService
from .note_service import NoteService

Base.metadata.create_all(bind=get_engine())
print("Database tables created!")

def create_services() -> tuple[NoteService, GroupService]:
    """Create services sharing the same CRUD instances."""
    note_crud = NoteCRUD()
    group_crud = GroupCRUD()
    return NoteService(note_crud), GroupService(group_crud, note_crud)
notes, groups = create_services()

if __name__ == "__main__":
    note = notes.create_note("Shopping", "milk, eggs")
    group = groups.create_group("Personal")
    groups.add_note(group.id, note.id)
    notes.view_note(note.id)
    print(groups.get_group_notes(group.id))


print("ok")