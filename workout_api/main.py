from fastapi import FastAPI

from workout_api.routers import api_router

# app = FastAPI()

# app.include_router(atleta_router)

# add_pagination(app)


app = FastAPI(title="WorkoutApi")


app.include_router(api_router)
