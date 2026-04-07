from app.Models.get_user import GetUserResponseModel
from pydantic import BaseModel, Field


class GetUsersResponseModel(BaseModel):
    """Модель ответа на запрос получения пользователей"""
    users: list[GetUserResponseModel]

    found_count: int = Field(
        ...,
        description="Найденное количество пользователей"
    )

    total_count: int = Field(
        ...,
        description="Общее количество пользователей"
    )
