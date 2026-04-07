import uuid
from datetime import datetime

from app.Models.create_user import CreateUserRequestModel
from pydantic import BaseModel, Field, field_validator, EmailStr
from typing import Optional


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

