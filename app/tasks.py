from datetime import datetime
from pathlib import Path

from markdown import markdown
from weasyprint import HTML

from .agents import generate_queries, summarize_result, sentiment_analysis, analyze_technical, generate_report
from .tools.news import search_news
from .tools.price import fetch_ohlcv
from .celery_app import celery_app


def run_analysis(ticker: str, company_name: str = ""):
    ticker = ticker.upper()

    # Tool: fetch price data with RSI and ATR indicators
    price_data = fetch_ohlcv(ticker)

    # Agent 1: Generate search queries
    queries = generate_queries(ticker, company_name)

    # Agent 2: Search and summarize news
    summaries = []
    for query in queries:
        results = search_news(query)
        for result in results:
            summary = summarize_result(ticker, result["title"], result["content"])
            summaries.append(summary)

    # Agent 3: Sentiment analysis
    sentiment = sentiment_analysis(ticker, summaries)

    # Agent 4: Technical analysis
    technical = analyze_technical(ticker, price_data)

    # Agent 5: Generate report (markdown)
    report = generate_report(ticker, price_data, sentiment, technical)
    if not report:
        raise ValueError("No report generated")

    # Create reports directory
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    date_str = datetime.now().strftime("%Y%m%d")

    # Save markdown report
    md_filename = f"{ticker}_{date_str}.md"
    md_filepath = reports_dir / md_filename
    md_filepath.write_text(report)
    print(f"Markdown report saved to {md_filepath}")

    # Convert to PDF
    html_content = markdown(report, output_format="html")
    pdf_filename = f"{ticker}_{date_str}.pdf"
    pdf_filepath = reports_dir / pdf_filename
    HTML(string=html_content).write_pdf(str(pdf_filepath))
    print(f"PDF report saved to {pdf_filepath}")


@celery_app.task
def analyze_stock(ticker: str, company_name: str = ""):
    run_analysis(ticker, company_name)
