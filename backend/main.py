from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from . import models, schemas
from .database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependency to get the database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    hashed_password = user.password + "notreallyhashed" # Placeholder for password hashing
    db_user = models.User(username=user.username, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/users/{user_id}", response_model=schemas.User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

@app.post("/users/{user_id}/accounts/", response_model=schemas.Account)
def create_account_for_user(
    user_id: int, account: schemas.AccountCreate, db: Session = Depends(get_db)
):
    db_account = models.Account(**account.dict(), owner_id=user_id)
    db.add(db_account)
    db.commit()
    db.refresh(db_account)
    return db_account

@app.get("/accounts/{account_id}", response_model=schemas.Account)
def read_account(account_id: int, db: Session = Depends(get_db)):
    db_account = db.query(models.Account).filter(models.Account.id == account_id).first()
    if db_account is None:
        raise HTTPException(status_code=404, detail="Account not found")
    return db_account

@app.post("/accounts/{account_id}/transactions/", response_model=schemas.Transaction)
def create_transaction_for_account(
    account_id: int, transaction: schemas.TransactionCreate, db: Session = Depends(get_db)
):
    db_transaction = models.Transaction(**transaction.dict(), account_id=account_id)
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    return db_transaction

@app.get("/transactions/{transaction_id}", response_model=schemas.Transaction)
def read_transaction(transaction_id: int, db: Session = Depends(get_db)):
    db_transaction = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    if db_transaction is None:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return db_transaction

@app.post("/accounts/{account_id}/deposit/")
def deposit_funds(account_id: int, amount: float, db: Session = Depends(get_db)):
    db_account = db.query(models.Account).filter(models.Account.id == account_id).first()
    if db_account is None:
        raise HTTPException(status_code=404, detail="Account not found")
    if amount <= 0:
        raise HTTPException(status_code=400, detail="Deposit amount must be positive")
    db_account.balance += amount
    db.add(models.Transaction(description="Deposit", amount=amount, account_id=account_id))
    db.commit()
    db.refresh(db_account)
    return {"message": f"Deposited {amount} into account {account_id}", "new_balance": db_account.balance}

@app.post("/accounts/{from_account_id}/transfer/{to_account_id}/")
def transfer_funds(
    from_account_id: int, to_account_id: int, amount: float, db: Session = Depends(get_db)
):
    if from_account_id == to_account_id:
        raise HTTPException(status_code=400, detail="Cannot transfer to the same account")

    from_account = db.query(models.Account).filter(models.Account.id == from_account_id).first()
    to_account = db.query(models.Account).filter(models.Account.id == to_account_id).first()

    if from_account is None or to_account is None:
        raise HTTPException(status_code=404, detail="One or both accounts not found")

    if from_account.balance < amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")

    from_account.balance -= amount
    to_account.balance += amount

    db.add(models.Transaction(description=f"Transfer to {to_account.account_name}", amount=-amount, account_id=from_account_id))
    db.add(models.Transaction(description=f"Transfer from {from_account.account_name}", amount=amount, account_id=to_account_id))
    db.commit()
    db.refresh(from_account)
    db.refresh(to_account)

    return {"message": f"Transferred {amount} from account {from_account_id} to {to_account_id}",
            "from_account_balance": from_account.balance,
            "to_account_balance": to_account.balance}

@app.post("/accounts/{account_id}/pay_bill/")
def pay_bill(account_id: int, amount: float, bill_description: str, db: Session = Depends(get_db)):
    db_account = db.query(models.Account).filter(models.Account.id == account_id).first()
    if db_account is None:
        raise HTTPException(status_code=404, detail="Account not found")
    if db_account.balance < amount:
        raise HTTPException(status_code=400, detail="Insufficient funds to pay bill")
    if amount <= 0:
        raise HTTPException(status_code=400, detail="Bill amount must be positive")

    db_account.balance -= amount
    db.add(models.Transaction(description=f"Bill Payment: {bill_description}", amount=-amount, account_id=account_id))
    db.commit()
    db.refresh(db_account)

    return {"message": f"Paid bill \'{bill_description}\' from account {account_id}", "new_balance": db_account.balance}

@app.get("/accounts/{account_id}/balance/")
def get_account_balance(account_id: int, db: Session = Depends(get_db)):
    db_account = db.query(models.Account).filter(models.Account.id == account_id).first()
    if db_account is None:
        raise HTTPException(status_code=404, detail="Account not found")
    return {"account_id": account_id, "balance": db_account.balance}
