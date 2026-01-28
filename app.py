
import os
from typing import List
import numpy as np
from onnxruntime import InferenceSession
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import asyncio

# Input
class PredictionInput(BaseModel):
    instances: List[List[List[List[float]]]]

# Variables
MODEL_PATH = "/app/model.onnx"
AIP_HEALTH_ROUTE = os.environ.get("AIP_HEALTH_ROUTE", "/health")
AIP_PREDICT_ROUTE = os.environ.get("AIP_PREDICT_ROUTE", "/predict")

# initiate serving server
app = FastAPI(title="Serving Model")

# load model
@app.on_event("startup")
async def load_inference_session():
    global session
    session = InferenceSession(MODEL_PATH)

# check health
@app.get(AIP_HEALTH_ROUTE, status_code=200)
async def health():
    if session is None:
        return dict(status="unhealthy model not loaded")
    return dict(status="healthz")


# prediction endpoint 
@app.post(AIP_PREDICT_ROUTE)
async def predict(input_data: PredictionInput):

    global session

    if session is None:
        raise HTTPException(status_code=503, detail="Model not loaded yet")

    instances = input_data.instances
    instances = np.array(instances).astype(np.float32)[0]

    # Get the input name
    input_name = session.get_inputs()[0].name

    # Run inference.
    outputs = session.run(None, {input_name: instances})
    print(outputs)

    return dict(predictions=outputs[0].tolist())
