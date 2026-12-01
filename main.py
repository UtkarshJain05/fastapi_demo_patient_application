from fastapi import FastAPI, Path, HTTPException
import json

app = FastAPI()

# helper function for reading or loading patients json file.
def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)

    return data

#  Get request is used to fetch the data. 
# Here '@' is decorator and 'app' is object of fastapi

@app.get('/')
def hello():
    return {'message':'Patient Management System API'}


@app.get('/about')
def about():
    return {'message':"Fully Functional API to manage your patient records"}

@app.get('/view')
def view():
    data = load_data()

    return data

# Patient id is string in data.
# Load complete patient data, Check for id existence ? Show Data : Error!
# ... --> tells that path param is req.

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description='ID of the Patient in DB', example = 'P001')):
    data = load_data()

    # Checking patient_id exists in data
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail='Patient Not Found!')