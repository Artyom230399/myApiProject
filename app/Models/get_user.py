from pydantic import BaseModel
from typing import Optional


class GetUserResponseModel(BaseModel):
    """Модель ответа на запрос получения пользователя"""
    user_id: str
    name: str
    email: str
    age: Optional[int]
    created_at: str
