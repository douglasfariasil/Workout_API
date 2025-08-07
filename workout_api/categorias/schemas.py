from pydantic import Field
from typing import Annotated
from workout_api.contrib.schemas import BaseSchema


class Categorioa(BaseSchema):
    nome: Annotated[str, Field(description="Nome do categoria", example="Scale", max_length=10)]
    