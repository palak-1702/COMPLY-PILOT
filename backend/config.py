import os
from dotenv import load_dotenv


def load_config(app) -> None:
    # Load .env if present
    load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
    load_dotenv()  # also load from project root if present

    app.config.update(
        SECRET_KEY=os.getenv("SECRET_KEY", "dev-secret"),
        CORS_SUPPORTS_CREDENTIALS=True,
    )


def get_bool_env(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}



