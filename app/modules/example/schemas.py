from typing import Optional
from sqlmodel import SQLModel

class ExampleCreate(SQLModel):
    name: str
    description: str