import os
from typing import Optional

from sqlmodel import Field, Session, SQLModel, create_engine

engine = create_engine(os.environ.get("DATABASE_URL", "sqlite:///./dev.db"))

def get_db_session():
    with Session(engine) as session:
        yield session # --> digunakan untuk db operation


class Note(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    title: str = Field(default="Untitled")
    content: Optional[str] = Field(default="")
