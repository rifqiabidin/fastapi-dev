from fastapi import Depends, FastAPI, HTTPException
from scalar_fastapi import get_scalar_api_reference
from sqlmodel import Session, select

from app.database import Note, get_db_session
from app.schema import NoteCreate, NoteRead

app = FastAPI(
    title="FastAPI - Devscale",
    version="1.0",
)

@app.post("/notes")
def create_note(note: NoteCreate, db: Session = Depends(get_db_session)):
    new_note = Note(title=note.title, content=note.content)
    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note.model_dump()

@app.get("/notes", response_model=list[NoteRead])
def get_notes(db: Session = Depends(get_db_session)):
    notes = db.exec(select(Note)).all()
    return notes

@app.get(f"/notes/{id}", response_model = NoteRead )
def get_note(note_id: int, db: Session = Depends(get_db_session)):
    note = db.get(Note, note_id)
    if not note:
        raise HTTPException(status_code = 404, detail = "Note not found")
    return note

"""
def handle_params(limit: int = 10, skip: int = 5,
filter: str = None):
    return {"limit": limit, "skip": skip}


@app.get("/notes")
def get_notes(query: dict = Depends(handle_params)):
    return {"notes": [], "query": query}


@app.get("/products")
def get_products(query: dict = Depends(handle_params)):
    return {"products": [], "query": query} """


@app.get("/scalar")
def scalar():
    return get_scalar_api_reference(
        title="FastAPI-Devscale", openapi_url="/openapi.json"
    )
