from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    # Database
    db_name: str = "jobsdb"
    db_user: str = "jobsuser"
    db_password: str = "jobspass123"
    db_host: str = "localhost"
    db_port: int = 5432

    # Scraper
    scrape_interval_hours: int = 6
    request_delay_seconds: int = 2
    user_agent: str = "Mozilla/5.0"

    # App
    debug: bool = True
    log_level: str = "INFO"

    @property
    def database_url(self):
        return (
            f"postgresql://{self.db_user}:{self.db_password}"
            f"@{self.db_host}:{self.db_port}/{self.db_name}"
        )

    class Config:
        env_file = ".env"

settings = Settings()
