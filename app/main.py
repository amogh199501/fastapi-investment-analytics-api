from fastapi import FastAPI

from .models import InvestmentPerformanceRequest, InvestmentPerformanceResponse
from .service import calculate_performance

app = FastAPI(
    title="Investment Analytics API",
    version="1.0.0",
    description="Sanitized portfolio sample demonstrating FastAPI and analytics business logic.",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/analytics/performance", response_model=InvestmentPerformanceResponse)
def performance(request: InvestmentPerformanceRequest) -> InvestmentPerformanceResponse:
    return calculate_performance(request)
