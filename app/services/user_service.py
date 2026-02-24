from app.models.user_model import User
from app.core.logging_config import logger
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token
)


class UserService:

    def __init__(self, repo):
        self.repo = repo


    def register(self, user_data):

        # Check if username already exists
        existing_user = self.repo.get_by_username(user_data.username)

        if existing_user:
            raise ValueError("Username already exists")

        # Hash password (base64 + bcrypt if implemented)
        hashed_pw = hash_password(user_data.password)

        user = User(
            username=user_data.username,
            email=user_data.email,
            hashed_password=hashed_pw,
            role=user_data.role
        )

        return self.repo.create(user)


    def login(self, user_data):

        user = self.repo.get_by_username(user_data.username)

        if not user:
            return None

        if not verify_password(user_data.password, user.hashed_password):
            return None

        # Create both tokens
        access_token = create_access_token({
            "sub": user.username,
            "role": user.role
        })

        refresh_token = create_refresh_token({
            "sub": user.username
        })

        # Save refresh token in DB
        self.repo.save_refresh_token(user.id, refresh_token)

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }


