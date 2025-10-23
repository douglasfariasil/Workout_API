# Workout_API

## Visão geral

API para gerenciamento de atletas, categorias e centros de treinamento construída com FastAPI e SQLAlchemy. Suporta filtros por query params, paginação (limit/offset) e tratamento de integridade (IntegrityError) com resposta customizada.

## Requisitos

- Python 3.10+ (virtualenv recomendado)
- Docker & Docker Compose (opcional, para banco MySQL)
- make (opcional)
- MySQL (se não usar Docker)

## Instalação (ambiente local)

1. Criar e ativar virtualenv:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Instalar dependências:

```bash
pip install -r requirements.txt
# Caso não exista requirements.txt, instalar:
# pip install fastapi uvicorn sqlalchemy alembic fastapi-pagination pymysql
```

## Configuração do banco (Docker)

O projeto inclui um `docker-compose.yml`. Recomendações:

- Remover a chave `version:` do `docker-compose.yml` para evitar warnings modernos.

Exemplo mínimo corrigido:

```yaml
services:
  db:
    image: mysql:8.0
    restart: always
    environment:
      MYSQL_ROOT_PASSWORD: workoutapi
      MYSQL_DATABASE: workoutapi
      MYSQL_USER: workoutapi
      MYSQL_PASSWORD: workoutapi
    ports:
      - "3306:3306"
    volumes:
      - db_data:/var/lib/mysql

  app:
    build: .
    command: uvicorn workout_api.main:app --reload
    depends_on:
      - db
    environment:
      MYSQL_USER: workoutapi
      MYSQL_PASSWORD: workoutapi
      MYSQL_HOST: db
      MYSQL_DATABASE: workoutapi
    volumes:
      - .:/app

volumes:
  db_data:
```

Observação: se o Docker daemon não estiver rodando, iniciar com:

```bash
sudo systemctl start docker
# ou rodar docker-compose com sudo até configurar permissões
```

## Migrações (Alembic)

1. Instalar alembic:

```bash
pip install alembic
```

2. Criar migration inicial:

```bash
alembic revision --autogenerate -m "init_db"
alembic upgrade head
```

## Alembic e import de modelos

Para evitar import circular no `alembic/env.py`, importe apenas o `Base` que agrega os modelos (arquivo agregador). Exemplo de agregador:

```python
// filepath: /home/douglas/Workout_API/workout_api/contrib/models.py
from sqlalchemy.orm import declarative_base

BaseModel = declarative_base()

# Importar modelos para registrar no metadata
from workout_api.atleta.models import AtletaModel
from workout_api.categorias.models import CategoriaModel
from workout_api.centro_treinamento.models import CentroTreinamentoModel
```

No `alembic/env.py` apenas importe `BaseModel`:

```python
from workout_api.contrib.models import BaseModel
target_metadata = BaseModel.metadata
```

## Uso

1. Rodar usando uvicorn:

```bash
uvicorn workout_api.main:app --reload
```

2. Endpoints principais (exemplos):

- GET /atletas - lista atletas (suporta filtros e paginação)
- POST /atletas - cria atleta

Query parameters (filtros)

- nome: filtra atletas por nome (pesquisa parcial, ilike)
- cpf: filtra atletas por CPF exato

Exemplo:

```bash
GET /atletas?nome=João&cpf=12345678900&limit=10&offset=0
```

## Paginação

A API usa fastapi-pagination configurada para `limit` e `offset`. Exemplo:

- limit: número de itens por página
- offset: deslocamento (início)

## Tratamento de Integridade

Ao tentar inserir um atleta com CPF já existente, a API captura `sqlalchemy.exc.IntegrityError` e devolve:

- status_code: 303
- body:

```json
{ "detail": "Já existe um atleta cadastrado com o cpf: 12345678900" }
```

## Estrutura do projeto

- workout_api/
  - main.py # entrada da aplicação FastAPI
  - routers.py # inclusão dos routers (atletas, categorias, centros)
  - atleta/ # módulo atleta (models, controller, schema)
  - categorias/ # módulo categorias
  - centro_treinamento/ # módulo centro de treinamento
  - contrib/
    - models.py # BaseModel + import agregador dos modelos
  - alembic/ # migrações

## Dicas de resolução de erros comuns

- "No module named workout_api.atleta.models": crie **init**.py nas pastas do pacote e garanta que o diretório raiz esteja no PYTHONPATH (ao rodar alembic, adicione sys.path antes dos imports).
- "circular import" no alembic: importe apenas o arquivo agregador (`contrib.models`) que registra todos os modelos no metadata.
- Se `docker-compose` reclamar de `version must be a string` ou `version is obsolete`, remova a chave `version:`.

## Contribuição

- Abrir issue descrevendo bug ou feature.
- Submeter PR com testes e documentação.

## Licença

Adicionar a sua licença (ex.: MIT) conforme desejar.

## Contato

Projeto local em /home/douglas/Workout_API — ajustar variáveis de ambiente conforme necessário.
