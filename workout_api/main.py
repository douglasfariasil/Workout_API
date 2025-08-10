from fastapi import FastAPI

from workout_api.routers import api_router

app = FastAPI()

app = FastAPI(title="Workout API", version="1.0.0")
app.include_router(api_router)

# @uvicorn workout_api.main:app --reload para rodar o servidor FastAPI :=> ([{'make run'}])
