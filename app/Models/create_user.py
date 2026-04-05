from pydantic import BaseModel, Field, field_validator, EmailStr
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
        name = name.strip()
        names_list: list = name.split()

        if len(names_list) != 1:
            raise ValueError('В поле "name" должно быть только имя')

        names_list = name.split("-")

        for part_name in names_list:
            if not part_name.istitle():
                raise ValueError('Каждая часть составного имени должна начинаться с заглавной буквы')

        if not name.istitle():
            raise ValueError('Имя должно начинаться с заглавной буквы')
