from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="JOBFIT_")

    app_name: str = "jobfit"
    data_dir: str = "data"


settings = Settings()
