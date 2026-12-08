from alembic import context

from app.config.settings import settings
from app.database.base import Base
from app.models.user_model import User


config = context.config

config.set_main_option(
    "sqlalchemy.url",
    settings.DATABASE_URL.replace("%", "%%")
)

target_metadata = Base.metadata