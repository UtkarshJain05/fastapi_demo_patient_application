from fastapi import FastAPI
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