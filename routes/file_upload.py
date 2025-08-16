from fastapi import UploadFile, Form, FastAPI, HTTPException, status, APIRouter, File
import shutil
import os

router = APIRouter(
    prefix="/upload",
    tags=["upload_file"]
)

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post('/')
async def upload_file(
    username: str = Form(...),
    file: UploadFile = File(...)
):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return{
        "username" : username,
        "filename" : file.filename,
        "file-type": file.content_type
    }