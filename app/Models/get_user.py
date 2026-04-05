import uuid
from pydantic import BaseModel
from typing import Optional


class GetUserResponseModel(BaseModel):
    """Модель для ответа с данными пользователя"""
    Guid: uuid.uuid1()
    name: str
    email: str
    age: Optional[int]
    created_at: str
