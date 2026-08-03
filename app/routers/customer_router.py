from database import get_db
from fastapi import APIRouter, Depends, status
from services import customer_service
from sqlalchemy.orm import Session

from schemas.customer_schema import CustomerCreate, CustomerRead, CustomerUpdate

router = APIRouter(prefix="/customers", tags=["Customers"])

@router.get("/", response_model=list[CustomerRead])
def list_customers(db: Session = Depends(get_db)):
    return customer_service.list_customers(db)

@router.get("/{id}", response_model=CustomerRead)
def get_customer(id: int, db: Session = Depends(get_db)):
    return customer_service.get_customer(db, id)

@router.post("/", response_model=CustomerRead, status_code=status.HTTP_201_CREATED)
def create_customer(data: CustomerCreate, db: Session = Depends(get_db)):
    return customer_service.create_customer(db, data)

@router.put("/{id}", response_model=CustomerRead)
def update_customer(id: int, data: CustomerUpdate, db: Session = Depends(get_db)):
    return customer_service.update_customer(db, id, data)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_customer(id: int, db: Session = Depends(get_db)):
    return customer_service.delete_customer(db, id)
