
from pydantic import BaseModel, ConfigDict


class CustomerBase(BaseModel):
    first_name: str
    last_name: str
    email: str | None = None
    phone_number: int | None = None

class CustomerCreate(CustomerBase):
    pass

class CustomerUpdate(CustomerBase):
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    phone_number: int | None = None

class CustomerRead(CustomerBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
