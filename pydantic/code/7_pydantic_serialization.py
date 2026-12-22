from pydantic import BaseModel, computed_field


class Employee(BaseModel):
    name : str 
    age : int 
    height : float #mtr
    weight : float #kgs

    @computed_field
    @property
    def bmi(self) -> float :
        bmi = round(self.weight / (self.height ** 2), 2)
        return bmi


employee_info = {
    "name": "Pritam Mahanta",
    "age": 23,
    "height": 1.85,
    "weight": 78 
}

employee = Employee(**employee_info)

employee_dict = employee.model_dump() 

print(employee_dict) 
print(type(employee_dict))


employee_json = employee.model_dump_json() 

print(employee_json)
print(type(employee_json))