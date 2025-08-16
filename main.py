from routes import tasks_routes
from fastapi import FastAPI, middleware
from routes import file_upload
from middleware.logging_middleware import middleware
from middleware.cors_middleware import setup_cors
from customException.custom import ItemNotFound, item_not_found

app = FastAPI()
app.middleware("http")(middleware)

app.include_router(tasks_routes.router)
app.include_router(file_upload.router)

setup_cors(app)

app.add_exception_handler(ItemNotFound, item_not_found)

@app.get("/")
def root():
    return {"message": "welcome to fast api"}