from .utils import oa_client
from .schemas import QueryList
from .prompts import QUERY_SYSTEM_PROMPT, REPORT_SYSTEM_PROMPT, SUMMARIZER_SYSTEM_PROMPT, SENTIMENT_SYSTEM_PROMPT, TECHNICAL_SYSTEM_PROMPT
from .schemas import SentimentResult, TechnicalContext

MODEL_1 = "google/gemini-3-flash-preview"

def generate_queries(ticker: str, company_name = ""):
    response = oa_client.chat.completions.parse(
        model = MODEL_1,
        messages = [
            {"role": "system", "content": QUERY_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Generate 3 search queries about {ticker} {company_name} that will support analysis to do stock trading whether i will need to BUY/SELL/HOLD the stock. The queries should be concise and focused on financial analysis."
            },
        ],
        response_format = QueryList
    )
    if response is None:
        raise ValueError("No response received from Openrouter")
    
    return response.choices[0].message.parsed.queries

def summarize_result(ticker: str, title:str, content:str):
    response = oa_client.chat.completions.create(
        model = MODEL_1,
        messages = [
            {"role": "system", "content": SUMMARIZER_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Summarize the following news article about {ticker}:\n\nTitle: {title}\nContent: {content}"
            },
        ],
    )
    
    if response is None:
        raise ValueError("No response received from Openrouter")
    
    return response.choices[0].message.content

def sentiment_analysis(ticker: str, summaries:list[str]) -> SentimentResult:
    if not summaries:
        summaries = ["No relevant news found."]
        
    summaries_text = "\n\n".join(f"- {s}" for s in summaries)
    
    response = oa_client.chat.completions.parse(
        model = MODEL_1,
        messages = [
            {"role": "system", "content": SENTIMENT_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Analyze the following summarized news articles about {ticker} and provide an overall sentiment score:\n\n{summaries_text}"
            },
        ],
        response_format = SentimentResult
    )
    if response is None:
        raise ValueError("No response received from the LLM")
    
    return response.choices[0].message.parsed

def analyze_technical(ticker: str, ohlcv_data: dict) -> TechnicalContext:
    response = oa_client.chat.completions.parse(
        model = MODEL_1,
        messages = [
            {"role": "system", "content": TECHNICAL_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Analyze the following OHLCV data for {ticker} and provide technical analysis:\n\n{ohlcv_data}"
            },
        ],
        response_format = TechnicalContext
    )
    if response is None:
        raise ValueError("No response received from the LLM")
    
    return response.choices[0].message.parsed

def generate_report(ticker: str, price_data: dict, sentiment: SentimentResult, technical: TechnicalContext) -> str:
    response = oa_client.chat.completions.create(
        model=MODEL_1,
        messages=[
            {"role": "system", "content": REPORT_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Based on the following sentiment analysis and technical analysis for {ticker}, generate a comprehensive trading report in markdown format:\n\nSentiment: {sentiment}\nTechnical: {technical}\nPrice Data: {price_data}"
            },
        ],
    )
    if response is None:
        raise ValueError("No response received from the LLM")

    return response.choices[0].message.content
    
    
    
    
        
    