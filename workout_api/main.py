from fastapi import FastAPI
from fastapi_pagination import add_pagination
from routes.atleta import router as atleta_router

app = FastAPI()

app.include_router(atleta_router)

add_pagination(app)
