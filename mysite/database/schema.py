from pydantic import BaseModel
from .models import StatusChoices
from typing import Optional
from datetime import date

class UserProfileRegisterSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: str
    password: str
    age: int
    phone_number: Optional[str]
    status: StatusChoices

class UserProfileLoginSchema(BaseModel):
    username: str
    password: str

class UserProfileUpdateSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: str
    age: int
    phone_number: Optional[str]
    avatar: Optional[str]
    status: StatusChoices

class UserProfileOutputSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: str
    age: int
    phone_number: Optional[str]
    avatar: Optional[str]
    status: StatusChoices
    registered_date: date
