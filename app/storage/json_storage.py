import json
import os

from  app.Models.get_user import GetUserResponseModel
from typing import List, Optional
from pathlib import Path
from app.Models.user import UserModel


DATA_DIR = "data"
USERS_FILE_PATH = Path(os.path.join(DATA_DIR, "users.json"))


class JsonStorage:

    @staticmethod
    def storage_exist() -> Optional[bool]:
        return USERS_FILE_PATH.exists()


    def get_users_from_storage(self) -> list:
        if not self.storage_exist():
            return []

        try:
            with open(USERS_FILE_PATH, 'r', encoding='utf-8-sig') as f:
                data = json.load(f)
                users = data.get("users", [])

                if not users:
                    return []

                return users

        except json.JSONDecodeError:
            return []

        except KeyError:
            return []


    def get_user(self, user_id: str) -> Optional[GetUserResponseModel]:
        users = self.get_users_from_storage()

        if not users:
            return None

        found_user = None

        for user in users:
            if user["user_id"] == user_id:
                found_user = GetUserResponseModel(
                    user_id=user["user_id"],
                    name=user["name"],
                    email=user["email"],
                    age=user["age"],
                    created_at=user["created_at"],
                )
                break

        return found_user


    def get_users(
            self,
            name: str = None,
            email: str = None,
            skip: Optional[int] = 0,
            take: Optional[int] = 1000,
    ) -> List[GetUserResponseModel]:
        users = self.get_users_from_storage()

        if not users:
            return []

        if skip == 0:
            users_with_pagination = users[:take]
        else:
            users_with_pagination = users[skip:skip + take]

        users_with_filter = []

        if (name is not None) or (email is not None):

            if (name is not None) and (email is not None):

                for user in users_with_pagination:
                    if (user["name"] == name) and (user["email"] == email):
                        users_with_filter.append(GetUserResponseModel.model_validate(user))


            elif name is not None:
                for user in users_with_pagination:
                    if user["name"] == name:
                        user = GetUserResponseModel.model_validate(user)
                        users_with_filter.append(user)

            else:
                for user in users_with_pagination:
                    if user["email"] == email:
                        user = GetUserResponseModel.model_validate(user)
                        users_with_filter.append(user)

            return users_with_filter

        else:
            return [GetUserResponseModel.model_validate(user) for user in users_with_pagination]


    def create_user(self, user: UserModel) -> Optional[str]:
        users = self.get_users_from_storage()

        if not users:
            return None

        user_dict = user.model_dump(mode='json')
        users.append(user_dict)

        try:
            with open(USERS_FILE_PATH, 'w', encoding='utf-8-sig') as file:
                json.dump(users, file, ensure_ascii=False, indent=2)

        except json.JSONDecodeError:
            return None

        return user.user_id



