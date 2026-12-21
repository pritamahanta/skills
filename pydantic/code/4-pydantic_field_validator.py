from pydantic import BaseModel, EmailStr, field_validator
from typing import List
from fastapi import HTTPException


# one thing to note is field_validator works in two modes before type coercion and after type coercion
# by default the modes stays in = after type coercion


class Employee(BaseModel):
    name : str
    email: EmailStr
    age: int
    married: bool = False
    allergies: List[str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, email):

        valid_domain = ["uco.com", "sbi.com"]
        domain_name = email.split('@')[-1] 

        if domain_name not in valid_domain:
            raise HTTPException("invalid domain name")
        else: return email

    @field_validator("name")
    @classmethod
    def name_transformer(cls, name):
        return name.upper()

    @field_validator("age", mode="before")
    @classmethod
    def valid_age(cls, age):

        if 0 < age < 100:
            return age 
        else: raise HTTPException("Invalid age")


employee_info = {
    "name" : "Pritam Mahanta",
    "email": "abc@uco.com",
    "age": "23",
    "married": False,
    "allergies": ["dust", "pollen"]
}

employee = Employee(**employee_info) 

print(employee)
    
    