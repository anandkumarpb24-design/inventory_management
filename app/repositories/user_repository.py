from app.models.user_model import User,RefreshToken

class UserRepository:

    def __init__(self, db):
        self.db = db

    def create(self, user):
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def get_by_username(self, username):
        return self.db.query(User).filter(User.username == username).first()
    
    def save_refresh_token(self, user_id: int, token: str):
        refresh = RefreshToken(
            user_id=user_id,
            token=token
        )
        self.db.add(refresh)
        self.db.commit()
        self.db.refresh(refresh)
        return refresh


    def get_refresh_token(self, token: str):
        return self.db.query(RefreshToken).filter(
            RefreshToken.token == token
        ).first()


    def delete_refresh_token(self, token: str):
        refresh = self.get_refresh_token(token)

        if refresh:
            self.db.delete(refresh)
            self.db.commit()