from datetime import datetime
from app.models.user import User, UserCreate
from app.core.security import hash_password, verify_password

class UserService:
    def __init__(self):
        self.users = []
        self.counter = 1

    def create_user(self, data: UserCreate) -> User:
        # verificar si ya existe
        for u in self.users:
            if u.email == data.email:
                raise ValueError("Email already registered")

        user = User(
            id=self.counter,
            email=data.email,
            password_hash=hash_password(data.password),
            created_at=datetime.utcnow()
        )
        self.users.append(user)
        self.counter += 1
        return user

    def authenticate(self, email: str, password: str) -> User | None:
        for user in self.users:
            if user.email == email and verify_password(password, user.password_hash):
                return user
        return None

user_service = UserService()
