from typing import Annotated

from pydantic import Field, PositiveFloat
from workout_api.contrib.schemas import BaseSchema


class AtletaSchema(BaseSchema):
    id: int
    nome: Annotated[
        str, Field(description="Nome do atleta", example="João", max_length=50)
    ]
    cpf: Annotated[
        str,
        Field(description="CPF do atleta", example="123.456.789-00", max_length=11),
    ]
    idade: Annotated[int, Field(description="Idade do atleta", example=25, ge=0)]
    peso: Annotated[
        PositiveFloat, Field(description="Peso do atleta em kg", example=70.5, ge=0)
    ]
    altura: Annotated[
        PositiveFloat,
        Field(description="Altura do atleta em metros", example=1.75, ge=0),
    ]
    sexo: Annotated[
        str, Field(description="Sexo do atleta", example=["M"], max_length=1)
    ]

    # class Config:
    #     orm_mode = True
