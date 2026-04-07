from datetime import datetime

from app.models.create_user import CreateUserRequestModel
from pydantic import Field


class UserModel(CreateUserRequestModel):
    """Модель пользователя"""
    user_id: str = Field(
        ...,
        description="id пользователя"
    )

    created_at: datetime = Field(
        ...,
        description="время создания пользователя"
    )

