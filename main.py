from fastapi import FastAPI
from api.v1.routes import router as task_router
import models.database_model as dbModel
from config import engine


app = FastAPI()

app.include_router(task_router)

dbModel.Base.metadata.create_all(bind=engine)