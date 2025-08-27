import os

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # A variável de ambiente DATABASE_USER do docker-compose.yml irá sobreescrever o valor padrão
    MYSQL_USER: str = Field(
        default=os.environ.get("MYSQL_USER"), description="MySQL username"
    )
    MYSQL_PASSWORD: str = Field(
        default=os.environ.get("MYSQL_PASSWORD"), description="MySQL password"
    )
    # A variável DATABASE_HOST será o nome do serviço do banco de dados no Docker Compose (db) como host
    MYSQL_HOST: str = Field(
        default=os.environ.get("MYSQL_HOST"), description="MySQL host"
    )
    MYSQL_DB: str = Field(
        default=os.environ.get("MYSQL_DATABASE"), description="MySQL database name"
    )

    # A URL de conexão agora usa as variáveis de ambiente
    DB_URL: str = Field(
        default=f"mysql+asyncpg://{os.environ.get('MYSQL_USER')}:{os.environ.get('MYSQL_PASSWORD')}@{os.environ.get('MYSQL_HOST')}/{os.environ.get('MYSQL_DATABASE')}",
        description="Database connection URL for the workout_api",
    )  # Adicione outras configurações, como chaves de API, modo de depuração, etc.

    class Config:
        env_file = ".env"  # Carregar variáveis de ambiente do arquivo .env
        # env_file_encoding = "utf-8"


settings = Settings()
# workout:workout@localhost/workout
