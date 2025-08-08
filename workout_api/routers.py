from fastapi import APIRouter

from workout_api.atleta.controllers import router as atleta
from workout_api.categorias.controller import router as categoria
from workout_api.centro_treinamento.controller import router as centro_treinamento

api_router = APIRouter()
api_router.include_router(atleta, prefix="atleta", tags=["atleta/"])
api_router.include_router(categoria, prefix="categoria", tags=["categoria"])
api_router.include_router(
    centro_treinamento, prefix="/centro-treinamento", tags=["centro-treinamento"]
)
