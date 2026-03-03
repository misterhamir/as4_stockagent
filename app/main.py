from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference
from pydantic import BaseModel

from .tasks import analyze_stock

app = FastAPI(title="Trading Analysis API")


class AnalyzeRequest(BaseModel):
    ticker: str
    company_name: str = ""


@app.post("/analyze")
def start_analysis(request: AnalyzeRequest):
    """Run analysis in background and return immediately"""
    analyze_stock.delay(request.ticker, request.company_name)
    return {"message": "Processing!"}


@app.get("/scalar")
def get_scalar():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )