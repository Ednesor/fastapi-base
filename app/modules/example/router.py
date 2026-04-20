from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.core.database import get_session
from app.modules.example import service
from app.modules.example.schemas import ExampleCreate

router = APIRouter(prefix="/example", tags=["Example"])

@router.post("/")
def create_example(
  example: ExampleCreate,
  session: Session = Depends(get_session)
):
  return service.create_example(session, example)

@router.get("/{example_id}")
def read_example(
  example_id: int,
  session: Session = Depends(get_session)
):
  return service.get_example(session, example_id)