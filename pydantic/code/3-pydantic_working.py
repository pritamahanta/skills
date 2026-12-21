from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated


class Employee(BaseModel):
    name: str = Field(max_length=50)
    email: EmailStr
    url: Annotated[AnyUrl, Field(default="google.com", description="Provide the url", )]
    age: int = Field(ge=18, lt = 30)
    weight: float = Field(gt = 0)
    # disable: Annotated[bool, Field(default=False, description="The patient disabled or not")] 
    courses: Annotated[List[str], Field(default=None, max_length=5)]
    # contacts: Optional[Dict[str, str]] = None


employee_info = {
    "name": "Pritam", 
    "email" : "abc@gmail.com",
    "age": "23",
    "weight": 78.0,
    'courses': ["Physics", "Math", "Chemistry"],
    # "contacts": {"Phone": "123452", "Email": "alwkejnt@gmail.com"}
}

employee1 = Employee(**employee_info)


def insert_employee_into_db(employee1: Employee):

    print(employee1)

    # print(employee1.name)
    # print(employee1.age) 
    print(employee1.url)
    print("Inserted into db")



def update_employee_into_db(employee1: Employee):

    print(employee1.name)
    print(employee1.age) 
    print("Updated into db")


insert_employee_into_db(employee1)