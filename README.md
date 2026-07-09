# FastAPI Investment Analytics API

A portfolio-ready backend service demonstrating FastAPI, Pydantic validation, financial metric calculations, API documentation and automated testing.

## Endpoints

- `GET /health`
- `POST /v1/analytics/performance`

## Metrics

- **TVPI** = (Distribution + Valuation) / Paid-in Capital
- **DPI** = Distribution / Paid-in Capital
- **RVPI** = Valuation / Paid-in Capital
- **Unfunded Commitment** = max(Commitment - Paid-in Capital, 0)

## Run

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open Swagger UI at:

```text
http://127.0.0.1:8000/docs
```

## Example request

```json
{
  "investment_id": "INV-001",
  "investment_name": "Northwind Growth Fund",
  "commitment": 1500000,
  "paid_in_capital": 1000000,
  "distribution": 275000,
  "valuation": 950000
}
```

## Impact story

This sample reflects experience building REST APIs for report generation, file processing, SQL-backed services and external API integrations, with documented schemas and testable business logic.

## Portfolio safety

All data and names are synthetic. No client code or proprietary calculation engine is included.
