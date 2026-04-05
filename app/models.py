import uuid
from pydantic import BaseModel, Field, field_validator, EmailStr, create_model
from typing import Optional


class CreateUserRequestModel(BaseModel):
    """Модель для создания пользователя"""
    name: str = Field(
        ...,
        description="Имя пользователя"
    )

    email: EmailStr = Field(
        ...,
        description="Email пользователя"
    )

    age: Optional[int] = Field(
        None,
        ge=18,
        le=100,
        description="Возраст пользователя"
    )

    @classmethod
    @field_validator('name')
    def check_name(cls, name: str):
        validate_name(name)


class GetUserResponseModel(BaseModel):
    """Модель для ответа с данными пользователя"""
    Guid: uuid.uuid1()
    name: str
    email: str
    age: Optional[int]
    created_at: str


class UpdateUserRequestModel(BaseModel):
    """Модель для обновления пользователя"""
    name: Optional[str] = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Имя пользователя"
    )

    email: Optional[EmailStr] = Field(
        ...,
        description="Email пользователя"
    )

    age: Optional[int] = Field(
        None,
        ge=18,
        le=100,
        description="Возраст пользователя"
    )

    @classmethod
    @field_validator('name')
    def check_name(cls, name: str):
        validate_name(name)


def validate_name(name: str):
    name = name.strip()
    names_list : list = name.split()

    if len(names_list) != 1:
        raise ValueError('В поле "name" должно быть только имя')

    names_list = name.split("-")

    for part_name in names_list:
        if not part_name.istitle():
            raise ValueError('Каждая часть составного имени должна начинаться с заглавной буквы')

    if not name.istitle():
        raise ValueError('Имя должно начинаться с заглавной буквы')
