from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "投资研究报告智能生成系统"
    database_url: str = "sqlite:///./investment_research.db"
    environment: str = "local"


settings = Settings()
