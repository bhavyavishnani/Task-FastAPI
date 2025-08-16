from fastapi.responses import JSONResponse
from fastapi import Request, FastAPI, status


class ItemNotFound(Exception):
    def __init__(self, task_id):
        self.task_id = task_id
        
async def item_not_found(request: Request, exc: ItemNotFound):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"message": f"Task with id {exc.task_id} not found ❌"}
    )

