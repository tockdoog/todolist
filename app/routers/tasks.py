from fastapi import APIRouter, HTTPException, Query, status, Depends 
from app.database.database import get_session
from sqlmodel import Session, select
from app.models.enum import PriorityTask
from app.schemas.tasks import CreateTask, UpdateTask, PatchTask, ResponseTask
from app.models.tasks import Task as TableTask


router = APIRouter()




@router.get("/priority/{priority}", response_model= list[ResponseTask])
async def order_by_priority(priority: PriorityTask, session: Session = Depends(get_session), ):
    statment = select(TableTask).where(TableTask.priority == priority)
    results = session.exec(statment)
    tasks = results.all()
    return tasks


@router.get("/", response_model= list[ResponseTask])
async def get_tasks(session: Session = Depends(get_session), skip: int = Query(2), limit: int = Query(10)):
    statment = select(TableTask).offset(skip).limit(limit)
    results = session.exec(statment)
    tasks = results.all()
    return tasks


@router.get("/{id}", response_model= ResponseTask)
async def get_task(id: int, session: Session = Depends(get_session)):
    db_task = session.get(TableTask, id)
    if not db_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    
    return db_task




@router.post("/", response_model= ResponseTask, status_code=status.HTTP_201_CREATED)
async def create_task(task: CreateTask, session: Session = Depends(get_session)):
    new_task = TableTask(**task.model_dump())
    session.add(new_task)
    session.commit()
    session.refresh(new_task)
    return new_task


@router.put("/{id}", response_model=ResponseTask)
async def update_task(id: int, task: UpdateTask, session: Session = Depends(get_session)):
    db_task = session.get(TableTask, id)
    if not db_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    
    update_data = task.model_dump()

    for key, value in update_data.items():
        setattr(db_task, key, value)

    session.commit()
    session.refresh(db_task)
    return db_task


@router.patch("/{id}", response_model=ResponseTask)
async def patch_task(id: int, task: PatchTask, session: Session = Depends(get_session)):
    db_task = session.get(TableTask, id)
    if not db_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    
    patch_data = task.model_dump(exclude_unset=True)

    for key,value in patch_data.items():
        setattr(db_task, key, value)

    session.commit()
    session.refresh(db_task)
    return db_task


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(id: int, session: Session = Depends(get_session)):
    db_task = session.get(TableTask, id)
    if not db_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    
    session.delete(db_task)
    session.commit()
    return




