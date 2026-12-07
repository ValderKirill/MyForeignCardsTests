from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    base_url: str
    admin_login: str
    admin_password: str
    db_connection_string: str
    request_timeout: int = 10
    fake_password: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
