from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from src import analysis, classify
from src.agents import manager

app = FastAPI()
app.mount("/static", StaticFiles(directory=analysis.ROOT / "static"), name="static")

class Question(BaseModel):
    question: str = Field(min_length=3, max_length=500)

@app.get("/")
def home():
    return FileResponse(analysis.ROOT / "static" / "index.html")

@app.post("/api/ask")
def ask(body: Question):
    plan, findings = manager(body.question)
    return {"plan": plan, "findings": findings}

def pairs(series):
    return [{"label": str(k), "value": float(v)} for k, v in series.items()]

@app.get("/api/summary")
def summary():
    revenue = analysis.product_revenue().revenue
    reviews = classify.classified_reviews()
    return {
        "total": float(revenue.sum()),
        "orders": int(len(analysis.completed())),
        "reviews": int(len(reviews)),
        "charts": {
            "products": pairs(revenue),
            "months": pairs(analysis.monthly_sales()),
            "categories": pairs(reviews.category.value_counts()),
            "defects": pairs(classify.defect_rates().rate_per_100),
        },
    }
