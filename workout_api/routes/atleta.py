from app.database import get_db
from app.models import Atleta
from app.schemas.atleta import AtletaResponse
from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi_pagination import Page, paginate
from pydantic import BaseModel
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

router = APIRouter()


class AtletaResponse(BaseModel):
    nome: str
    centro_treinamento: str
    categoria: str

    class Config:
        orm_mode = True


@router.get("/atletas", response_model=Page[AtletaResponse])
def get_atletas(
    nome: str = Query(None, description="Filtrar pelo nome do atleta"),
    cpf: str = Query(None, description="Filtrar pelo CPF do atleta"),
    db: Session = Depends(get_db),
):
    query = db.query(Atleta)
    if nome:
        query = query.filter(Atleta.nome.ilike(f"%{nome}%"))
    if cpf:
        query = query.filter(Atleta.cpf == cpf)
    return paginate(query.all())


@router.post("/atletas", response_model=AtletaResponse)
def criar_atleta(atleta: AtletaResponse, db: Session = Depends(get_db)):
    novo_atleta = Atleta(**atleta.dict())
    try:
        db.add(novo_atleta)
        db.commit()
        db.refresh(novo_atleta)
        return novo_atleta
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=303,
            detail=f"Já existe um atleta cadastrado com o cpf: {atleta.cpf}",
        )
