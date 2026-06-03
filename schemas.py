from pydantic import BaseModel
from typing import List


class Item(BaseModel):
    product: str
    quantity: int


class Order(BaseModel):
    customer_name: str
    phone: str
    address: str
    items: List[Item]