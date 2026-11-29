from pydantic import BaseModel
from fastapi import FastAPI, HTTPException 
from sqlalchemy import select
from sqlalchemy.orm import Session
from database import engine
from models import CompanyDB         # NEW

app = FastAPI()

class Company(BaseModel):               # NEW
    id: int
    name: str
    sector: str

class CompanyUpdate(BaseModel):
    name: str
    sector: str

companies = [
    {"id": 1, "name": "TCS", "sector": "IT"},
    {"id": 2, "name": "Infosys", "sector": "IT"},
]

def find_company(company_id: int):
    for c in companies:
        if c["id"] == company_id:
            return c
    raise HTTPException(status_code=404, detail="Company not found")

@app.get("/companies")
def list_companies():
    with Session(engine) as session:
        rows = session.scalars(select(CompanyDB).order_by(CompanyDB.id)).all()
        result = []
        for c in rows:
            result.append({"id": c.id, "name": c.name, "sector": c.sector})
        return result

@app.post("/companies", status_code=201)
def add_company(company: Company):
    for c in companies:
        if c["id"] == company.id:
            raise HTTPException(status_code=409, detail="Company id already exists")
    companies.append(company.model_dump())
    return company

@app.get("/companies/{company_id}")
def get_company(company_id: int):
    return find_company(company_id)


@app.put("/companies/{company_id}")
def update_company(company_id: int, company: CompanyUpdate):
    c = find_company(company_id)
    c["name"] = company.name
    c["sector"] = company.sector
    return c

@app.delete("/companies/{company_id}", status_code=204)
def delete_company(company_id: int):
    c = find_company(company_id)
    companies.remove(c)