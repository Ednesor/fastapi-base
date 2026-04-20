from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from app.modules.example_child.models import ExampleChild  # Importar el modelo relacionado

class Example(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: str
    description: str
    
    example_child_id: int | None = Field(default=None, foreign_key="example_child.id", unique=True)
    example_child: Optional[ExampleChild] = Relationship(back_populates="example_parent")