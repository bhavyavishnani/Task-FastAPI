from models.tasks_model import Tasks, TaskOut
from fastapi import FastAPI, status, HTTPException, APIRouter
from typing import Dict
from customException.custom import ItemNotFound

router = APIRouter(
    prefix='/tasks',
    tags=["Tasks"]
)

tasks: Dict[int, dict] = {}
next_id = 0

@router.get('/', response_model=list[TaskOut])
def get_all():
    return list(tasks.values())

@router.get('/{task_id}', response_model=TaskOut,)
def get_task(task_id: int):
    if task_id not in tasks:
        raise ItemNotFound(task_id=task_id)
    
    return tasks[task_id]

@router.post('/', status_code=status.HTTP_201_CREATED)
def create(task: Tasks):
    global next_id
    
    newTask = {
        "id": next_id,
        "name": task.name,
        "description": task.description,
        "importance": task.importance,
        "created_at": task.created_at
    }

    tasks[next_id] = newTask

    next_id += 1

    return {"message": "new task created successfully"}


@router.put('/{task_id}')
def update_task(task_id: int, updated_task: Tasks):
    if task_id not in tasks:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="task not found")
    tasks[task_id].update(updated_task.model_dump())
    return {"message" : "updated successfully", "task": tasks[task_id]}

@router.delete('/{task_id}')
def delete_tasks(task_id: int):
    if task_id not in tasks:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="task not found")
    
    deleted_task = tasks.pop(task_id)
    return {"message" : "task deleted successfully", "task": deleted_task}