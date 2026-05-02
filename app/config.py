from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Discworld Persons Explorer"
    base_api_url: str = "https://discworld.acdh-dev.oeaw.ac.at/api/sample_project.person/"
    request_timeout_seconds: float = 10.0

    model_config = SettingsConfigDict(env_file=".env", env_prefix="APP_")


settings = Settings()
