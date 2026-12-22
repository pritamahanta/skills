from fastapi import FastAPI, Path, HTTPException, Query
import json
from pydantic import BaseModel, computed_field
from typing import Literal, Optional
from fastapi.responses import JSONResponse

app = FastAPI() 


class Patient(BaseModel):

    id : str
    name: str 
    city: str 
    age: int 
    gender: Literal["male", "female", "other"]
    height: float
    weight: float 

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / self.height ** 2) 

    @computed_field 
    @property
    def verdict(self) -> str:

        if self.bmi < 18.5: 
            return "Underweight"
        elif self.bmi < 25:
            return "Normal"
        elif self.bmi < 30:
            return "Overweight"
        else: return "Obese"

class Patient_Update(BaseModel):
    name: Optional[str] = None
    city: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[Literal["male", "female", "other"]] = None
    height: Optional[float] = None
    weight: Optional[float] = None

def load_data():
    with open("patients.json", "r") as f:
        data = json.load(f)

    return data 

def save_data(data):
    with open("patients.json", "w") as f:
        json.dump(data, f, indent=4)


@app.get("/") 
def hello():
    return {'message' : "Patient management system API"}

@app.get("/about") 
def about():
    return {'message' : "A fully functional API to manage your patient records"}

@app.get("/view")
def view():
    data = load_data() 
    return data 


@app.get("/patient/{patient_id}")
def view_patient(patient_id : str = Path(..., description="ID of the patient in the DB", examples="P001")):

    data = load_data() 

    if patient_id in data:
        return data[patient_id] 
    raise HTTPException(status_code=404, detail="Patient not found")

@app.get("/sort")
def sort_patients(sort_by : str = Query(..., description="Sort on the basis of height, weright or bmi"), 
                order: str = Query("asc", description="sort in asc or desc order")):

    valid_fields = ['height', 'weight', 'bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f'Invalid field, select from {valid_fields}')
    
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail="invalid order, select from asc or desc")

    data = load_data() 

    sort_order = True if order == 'desc' else False 
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)

    return sorted_data 


@app.post("/create")
def create_patient(patient: Patient):

    # load existing data 
    data = load_data()

    # check if the patient already exists or not
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient already exists")

    # new patient add to the DB 
    data[patient.id] = patient.model_dump(exclude={"id"})

    # save into the json file
    save_data(data)

    return JSONResponse(status_code=201, content="Patient created successfully")


@app.put("/edit")
def update_patient(patient_id : str, patient_update: Patient_Update):

    data = load_data() 

    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")

    existing_patient_info = data[patient_id]
    updated_patient_info = patient_update.model_dump(exclude_unset=True)

    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value 

    existing_patient_info['id'] = patient_id 
    patient_pydantic_obj = Patient(**existing_patient_info) 

    updated_patient_data = patient_pydantic_obj.model_dump(exclude={'id'})

    data[patient_id] = updated_patient_data    

    save_data(data) 

    return JSONResponse(status_code=200, content="Patient updated succesfully")


@app.delete("/delete")
def delete_patient(patient_id: str):

    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")

    # one way

    updated_data = {} 

    for key, value in data.items():
        if key == patient_id: continue 
        updated_data[key] = value

    save_data(updated_data)

    # another way

    # del data[patient_id]

    return JSONResponse(status_code=200, content="Patient delted succesfully")
