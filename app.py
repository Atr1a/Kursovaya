# app.py
from fastapi import FastAPI, HTTPException, UploadFile, File, Request
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import List
import shutil
import os

from models import SettlementFactory, Settlement
from repository import SettlementRepository
from analysis_service import AnalysisService
import tempfile
app = FastAPI(title="Settlement Analytics API")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


repo = SettlementRepository()
service = AnalysisService()


class SettlementIn(BaseModel):
    name: str
    settlement_type: str
    parent: str = None
    population: int
    budget: int
    head: str = None


class SettlementOut(SettlementIn):
    pass


@app.post("/settlements/", response_model=SettlementOut, status_code=201)
def add_settlement(s: SettlementIn):
    obj = SettlementFactory.create(
        name=s.name,
        settlement_type=s.settlement_type,
        parent=s.parent,
        population=s.population,
        budget=s.budget,
        head=s.head
    )
    repo.add(obj)
    return obj.to_dict()


@app.get("/settlements/", response_model=List[SettlementOut])
def list_settlements():
    return [s.to_dict() for s in repo.get_all()]



@app.post("/load_csv/")
def load_csv(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = tmp.name

    try:
        count = repo.load_from_csv(tmp_path)
    finally:
        os.remove(tmp_path)

    return {"loaded": count}


@app.get("/stats/")
def stats():
    settlements = repo.get_all()
    if not settlements:
        return JSONResponse(status_code=200, content={"message": "no settlements", "stats": {}})
    result = service.get_statistics(settlements)
    return result

@app.delete("/settlements/{settlement_id}/")
def delete_settlement(settlement_id: int):
    settlement = repo._session.query(Settlement).get(settlement_id)
    if not settlement:
        raise HTTPException(status_code=404, detail="Settlement not found")
    repo._session.delete(settlement)
    repo._session.commit()
    return {"deleted": settlement_id}

@app.post("/clear/")
def clear():
    repo.clear()
    return {"cleared": True}
