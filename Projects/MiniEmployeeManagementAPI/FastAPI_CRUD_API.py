'''
-> GET
-> POST
-> PUT
-> DELETE
-> Request Model
-> Response Model
-> Path Parameters
-> Query Parameters
-> Exception Handling
-> Swagger Testing
'''


from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List

app = FastAPI(
    title = "Employee Management API",
    version = "1.0"
)

#===============================
#Request Model
#===============================

class EmployeeRequest(BaseModel):

    employee_id: int

    employee_name: str = Field(
        min_length = 3,
        max_length = 50
    )

    designation: str

    salary: float = Field(
        gt = 0
    )

#===============================
#Response Model
#===============================

class EmployeeResponse(BaseModel):

    employee_id: int
    employee_name: str
    designation: str
    salary: float


#===============================
#Dummy Database
#===============================

employees = [
    {
        "employee_id": 1001,
        "employee_name": "Ramesh Srinivasan",
        "designation": "Architect",
        "salary": 100000
    },
    {
        "employee_id": 1002,
        "employee_name": "John",
        "designation": "Technical Lead",
        "salary": 90000
    }
]

#===============================
#Home API
#===============================

@app.get("/")
def home():

    return {
        "message": "Employee Management API"
    }


#===============================
#Get All Employees
#===============================

@app.get(
    "/employees",
    response_model = List[EmployeeResponse]
)
def get_employees():

    return employees


#===============================
#Get Employee By Id
#===============================

@app.get(
    "/employees/{employee_id}",
    response_model = EmployeeResponse
)
def get_employee(employee_id: int):

    for employee in employees:

        if employee["employee_id"] == employee_id:

            return employee

    raise HTTPException(
        status_code = 404,
        detail = "Employee Not Found"
    )

#===============================
#Post Employee
#===============================

@app.post(
    "/employees",
    response_model = EmployeeResponse
)
def create_employee(
        employee: EmployeeRequest
):

    for existing_employee in employees:

        if existing_employee["employee_id"] == employee.employee_id:

            raise HTTPException(
                status_code = 409,
                detail = "Employee Already Exists"
            )

    employee_data = employee.model_dump()

    employees.append(employee_data)

    return employee_data

#===============================
#PUT Employee
#===============================

@app.put(
    "/employees/{employee_id}",
    response_model = EmployeeResponse
)
def update_employee(
        employee_id: int,
        employee: EmployeeRequest
):

    for index, existing_employee in enumerate(employees):

        if existing_employee["employee_id"] == employee_id:

            employees[index] = employee.model_dump()

            return employees[index]

    raise HTTPException(
        status_code = 404,
        detail = "Employee Not Found"
    )

#===============================
#DELETE Employee
#===============================

@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):

    for index, employee in enumerate(employees):

        if employee["employee_id"] == employee_id:

            deleted_employee = employees.pop(index)

            return {
                "message": "Employee Deleted Successfully",
                "employee": deleted_employee
            }

    raise HTTPException(
        status_code = 404,
        detail = "Employee Not Found"
    )


#===============================
#Search Employee By Designation
#===============================

@app.get("/employees/search/")
def search_employee(
        designation: str
):

    result = [
        employee
        for employee in employees
        if employee["designation"].lower() == designation.lower()
    ]

    return result