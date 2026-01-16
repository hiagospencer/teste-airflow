# src/services/user_service.py
from src.exceptions import UserPipelineError
from src.validators.user_validator import is_valid_user


def validate_users(users):
    if not users:
        raise UserPipelineError("Nenhum usuário recebido da API")

    valid_users = [user for user in users if is_valid_user(user)]

    if not valid_users:
        raise UserPipelineError("Nenhum usuário válido encontrado")

    return valid_users
