from fastapi import FastAPI
import uvicorn
import dal
from connection import init_db ,coll

init_db(coll)

app = FastAPI()

@app.get("/employees/engineering/high-salary")
def get_engineering_high_salary_employees():
    return dal.get_engineering_high_salary_employees(coll)


@app.get("/employees/by-age-and-role")
def get_employees_by_age_and_role():
    return dal.get_employees_by_age_and_role(coll)


@app.get("/employees/top-seniority")
def get_top_seniority_employees_excluding_hr():
    return dal.get_top_seniority_employees_excluding_hr(coll)


@app.get("/employees/age-or-seniority")
def get_employees_by_age_or_seniority():
    return dal.get_employees_by_age_or_seniority(coll)


@app.get("/employees/managers/excluding-departments")
def get_managers_excluding_departments():
    return dal.get_managers_excluding_departments(coll)


@app.get("/employees/by-lastname-and-age")
def get_employees_by_lastname_and_age():
    return dal.get_employees_by_lastname_and_age(coll)


if __name__ == "__main__":
    uvicorn.run(app,host="localhost",port=8000)
