from pydantic import BaseModel



class Address(BaseModel):
    city: str 
    state: str 
    pin_code: int

class Employee(BaseModel):
    name : str 
    age : int 
    address : Address

address_info = {
    "city": "Siliguri",
    "state": "West Bengal",
    "pin_code": 734005
}

address = Address(**address_info)

employee_info = {
    "name": "Pritam Mahanta",
    "age": 23,
    "address": address
}

employee = Employee(**employee_info)

print(employee)