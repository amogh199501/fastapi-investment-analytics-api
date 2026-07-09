from pydantic import BaseModel, Field


class InvestmentPerformanceRequest(BaseModel):
    investment_id: str = Field(min_length=1)
    investment_name: str = Field(min_length=1)
    commitment: float = Field(ge=0)
    paid_in_capital: float = Field(gt=0)
    distribution: float = Field(ge=0)
    valuation: float = Field(ge=0)


class InvestmentPerformanceResponse(BaseModel):
    investment_id: str
    investment_name: str
    tvpi: float
    dpi: float
    rvpi: float
    unfunded_commitment: float
