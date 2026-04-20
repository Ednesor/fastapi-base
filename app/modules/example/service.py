from sqlmodel import Session, select
from sqlalchemy.orm import selectinload
from app.modules.example.models import Example
from app.modules.example.schemas import ExampleCreate

def create_example(session: Session, example_data: ExampleCreate):
    example = Example(**example_data.model_dump())
    session.add(example)
    session.commit()
    session.refresh(example)
    return example
  
def get_example(session: Session, example_id: int):
  statement = (
    select(Example)
    .where(Example.id == example_id)
    .options(selectinload(Example.example_child))  # Cargar la relación de ejemplo hijo
  )
  return session.exec(statement).first()