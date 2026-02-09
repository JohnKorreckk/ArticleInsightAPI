from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from parser import WebParser
from analyzer import Analyzer


app = FastAPI()


class InsightRequest(BaseModel):
    value: str
    metrics: list[str]

class ExtractRequest(BaseModel):
    url: str


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/insights")
def insights(request: InsightRequest):
    
    text = ""

    analyzer = Analyzer()

    metricValues = analyzer.get_metrics(request.value, request.metrics)

    return {
        "metrics": metricValues
    }


@app.post("/extract")
def extract(request: ExtractRequest):
    try:
        parser = WebParser(request.url)
        text = parser.extract_text()
        return {
            "text": text,
            "length": len(text)
        }
    except Exception:
       raise HTTPException(400, "Failed to extract article text")
