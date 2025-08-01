from typing import Annotated

from pydantic import BaseModel, Field, PositiveFloat


class AtletaSchema(BaseModel):
    id: int
    nome: Annotated[
        str, Field(description="Nome do atleta", examples="João", max_length=50)
    ]
    cpf: Annotated[
        str,
        Field(description="CPF do atleta", examples="123.456.789-00", max_length=11),
    ]
    idade: Annotated[int, Field(description="Idade do atleta", examples=25, ge=0)]
    peso: Annotated[
        PositiveFloat, Field(description="Peso do atleta em kg", examples=70.5, ge=0)
    ]
    altura: Annotated[
        PositiveFloat,
        Field(description="Altura do atleta em metros", examples=1.75, ge=0),
    ]
    sexo: Annotated[
        str, Field(description="Sexo do atleta", examples=["M"], max_length=1)
    ]

    # class Config:
    #     orm_mode = True
