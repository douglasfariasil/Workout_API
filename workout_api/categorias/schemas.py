from typing import Annotated

from pydantic import UUID4, Field

from workout_api.contrib.schemas import BaseSchema


class CategorioaIn(BaseSchema):
    nome: Annotated[
        str, Field(description="Nome do categoria", example="Scale", max_length=10)
    ]


class CategoriaOut(CategorioaIn):
    id: Annotated[UUID4, Field(description="Identificador da categoria")]
