from typing import Annotated

from pydantic import UUID4, Field

from workout_api.contrib.schemas import BaseSchema


class Categorioa(BaseSchema):
    nome: Annotated[
        str, Field(description="Nome do categoria", example="Scale", max_length=10)
    ]


class CategoriaIn(Categorioa):
    id: Annotated[UUID4, Field(description="ID do categoria", example=1)] = None
