from datetime import datetime
from pydantic import BaseModel, EmailStr

# DTOs (lo que entra/sale por la API)
class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Modelo que guardaremos en SQLite
# (por ahora lo manejamos como diccionarios simulando la DB
#   en el próximo paso hacemos sqlite real)
class User(BaseModel):
    id: int
    email: EmailStr
    password_hash: str
    gmail_token: str | None = None
    created_at: datetime
