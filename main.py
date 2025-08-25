from fastapi import FastAPI, Depends, Body
import uvicorn
from models.notes import Note
from settings import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from schemas import NoteData, NoteList, NoteBase

app = FastAPI(
    title="Мій крутий API з нотаток",
    version="1.0.0",
    description="Цей API дозволяє керувати нотатками",
)


@app.get("/greeting")
async def greeting():
    return {"message": "Hello, World!"}


@app.get("/notes")
async def get_list_note(db: AsyncSession = Depends(get_db)):
    all_notes = await db.scalars(select(Note))
    count = await db.scalar(select(func.count()).select_from(Note))
    return {"notes": all_notes.all(), "count": count}


@app.post("/notes", response_model=NoteData, status_code=201)
async def create_note(note: NoteBase, db: AsyncSession = Depends(get_db)):
    print(await db.scalar(select(Note)))

    new_note = Note(**note.model_dump())
    db.add(new_note)
    await db.commit()
    await db.refresh(new_note)
    return new_note


if __name__ == "__main__":
    uvicorn.run(f"{__name__}:app", reload=True, port=5040)
