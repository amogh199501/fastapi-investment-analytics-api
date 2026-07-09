from .models import InvestmentPerformanceRequest, InvestmentPerformanceResponse


def calculate_performance(request: InvestmentPerformanceRequest) -> InvestmentPerformanceResponse:
    paid_in = request.paid_in_capital
    return InvestmentPerformanceResponse(
        investment_id=request.investment_id,
        investment_name=request.investment_name,
        tvpi=round((request.distribution + request.valuation) / paid_in, 4),
        dpi=round(request.distribution / paid_in, 4),
        rvpi=round(request.valuation / paid_in, 4),
        unfunded_commitment=round(max(request.commitment - paid_in, 0), 2),
    )
