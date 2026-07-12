
# version corregida del proyecto - Lecture 6
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pickle
import pandas as pd
from mangum import Mangum

app = FastAPI()

with open("model/accident_risk_model.pkl", "rb") as f:
    model = pickle.load(f)

class InsuranceData(BaseModel):
    age: int
    vehicle_type: str
    driving_experience: str

@app.post("/riesgo")
def predict(data: InsuranceData):
    try:
        df = pd.DataFrame([data.dict()])
        prediction = model.predict(df)[0]
        return {"accident_risk": bool(prediction)}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

handler = Mangum(app)