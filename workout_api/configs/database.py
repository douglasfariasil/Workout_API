import os
from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

# Recomenda-se usar as variáveis de ambiente que foram definidas
# no arquivo docker-compose.yml
DATABASE_USER = os.environ.get("MYSQL_USER", "workout")
DATABASE_PASSWORD = os.environ.get("MYSQL_PASSWORD", "workout")
DATABASE_HOST = os.environ.get("MYSQL_HOST", "db")
DATABASE_NAME = os.environ.get("MYSQL_DATABASE", "workout")

# A URL de conexão usa o formato correto e o nome do serviço do Docker
DATABASE_URL = f"mysql+asyncmy://{DATABASE_USER}:{DATABASE_PASSWORD}@{DATABASE_HOST}/{DATABASE_NAME}"

# Cria o engine e a sessão de conexão com o banco de dados
engine = create_async_engine(DATABASE_URL, echo=True)

# Configura a sessão de forma assíncrona
async_session = sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Função que cria e gerencia a sessão de banco de dados.
    """
    async with async_session() as session:
        yield session
