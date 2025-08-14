from typing import Annotated, Optional

from pydantic import BaseModel, Field, PositiveFloat

from workout_api import atleta
from workout_api.categorias.schemas import CategoriaIn
from workout_api.centro_treinamento.schemas import CentroTreinamentoAtleta
from workout_api.contrib.schemas import BaseSchema, OutMixin


class Atleta(BaseSchema):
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
    categoria: Annotated[CategoriaIn, Field(description="Categoria do atleta")]
    centro_treinamento: Annotated[
        CentroTreinamentoAtleta, Field(description="Centro de treinamento do atleta")
    ]

    class AtletaIn(atleta):
        pass

    class AtletaOut(atleta, OutMixin):
        pass

    class AtletaUpdate(BaseSchema):
        nome: Annotated[
            Optional[str],
            Field(None, description="Nome do atleta", example="João", max_length=50),
        ]
        idade: Annotated[
            Optional[int], Field(None, description="Idade do atleta", example=25, ge=0)
        ]


class AtletaResponse(BaseModel):
    nome: str
    centro_treinamento: str
    categoria: str
