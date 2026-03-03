# Trading Analysis API

AI-powered stock analysis that generates BUY/SELL/HOLD recommendations.

## Setup

**Prerequisites:** Python 3.14+, Redis running on localhost:6379

```bash
# install deps
uv sync

# create .env
OPENROUTER_API_KEY=your_key_here
TAVILY_API_KEY=your_key_here
```

## Run

```bash
# Terminal 1 - API server
make dev

# Terminal 2 - Celery worker
make celery
```

## Usage

Send a POST request to analyze a stock:

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"ticker": "AAPL", "company_name": "Apple"}'
```

**Parameters:**
- `ticker` (required) - Stock symbol, e.g. "AAPL", "GOOGL", "TSLA"
- `company_name` (optional) - Full company name for better search results

**Response:**
```json
{"message": "Processing!"}
```

The analysis runs in the background. When done, check `reports/[TICKER]_[DATE].md` for the markdown report.

API docs: http://localhost:8000/scalar
