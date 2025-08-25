from pydantic import BaseModel, Field, ConfigDict


class NoteBase(BaseModel):
    name: str = Field(
        ..., max_length=25, description="Name of the note", examples=["Shopping"]
    )
    description: str
    done: bool = False

    model_config = ConfigDict(from_attributes=True)


class NoteData(NoteBase):
    id: int


class NoteList(BaseModel):
    notes: list[NoteBase]
    count: int
