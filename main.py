from fastapi import FastAPI
from api.v1.routes import router as task_router


app = FastAPI()

app.include_router(task_router)