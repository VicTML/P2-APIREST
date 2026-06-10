"""
Configuração da aplicação usando variáveis de ambiente
"""
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Configurações da aplicação"""
    
    # Banco de dados
    database_url: str = "postgresql://postgres:postgres@db:5432/api_rest_db"
    postgres_user: str = "postgres"
    postgres_password: str = "postgres"
    postgres_db: str = "api_rest_db"
    
    # FastAPI
    debug: bool = False
    api_title: str = "API REST - Gerenciamento de Produtos"
    api_description: str = "API REST completa para gerenciamento de produtos"
    api_version: str = "1.0.0"
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    
    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """
    Retorna as configurações da aplicação.
    
    Returns:
        Settings: Objeto com as configurações
    """
    return Settings()
