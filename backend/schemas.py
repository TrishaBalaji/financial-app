from pydantic import BaseModel
from typing import List

class UserBase(BaseModel):
    username: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    accounts: List["Account"] = []

    class Config:
        orm_mode = True

class AccountBase(BaseModel):
    account_name: str
    account_type: str
    balance: float = 0.0

class AccountCreate(AccountBase):
    pass

class Account(AccountBase):
    id: int
    owner_id: int
    transactions: List["Transaction"] = []

    class Config:
        orm_mode = True

class TransactionBase(BaseModel):
    description: str
    amount: float

class TransactionCreate(TransactionBase):
    pass

class Transaction(TransactionBase):
    id: int
    account_id: int

    class Config:
        orm_mode = True