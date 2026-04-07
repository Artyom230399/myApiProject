from app.Models.create_user import CreateUserRequestModel
from pydantic import create_model
from typing import Optional


"""Модель запроса на обновление пользователя"""
UpdateUserRequestModel = create_model(
    'UpdateUserRequestModel',
    __base__=CreateUserRequestModel,
    **{
        field_name: (Optional[field_info.annotation], None)
        for field_name, field_info in CreateUserRequestModel.model_fields.items()
    }
)
