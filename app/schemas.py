from pydantic import BaseModel, Field
from typing import Literal, Optional


class QueryList(BaseModel):
    queries: list[str] = Field(..., description="List of search queries to run")


class SentimentResult(BaseModel):
    score: Literal["positive", "negative", "neutral"] = Field(
        ..., description="Sentiment score (positive=bullish, negative=bearish)"
    )
    confidence: float = Field(..., description="Confidence score of the sentiment analysis")
    reason: str = Field(..., description="Reason for the sentiment score")


class TechnicalContext(BaseModel):
    # Trend
    trend: Literal["uptrend", "downtrend", "sideways"]
    trend_strength: Literal["strong", "moderate", "weak"]

    # Key levels
    support_level: float = Field(..., description="Key support level for the stock")
    resistance_level: float = Field(..., description="Key resistance level for the stock")
    current_price: float = Field(..., description="Current price of the stock")

    # Momentum
    rsi: float = Field(..., ge=0, le=100, description="RSI value (0-100)")
    rsi_signal: Literal["overbought", "oversold", "neutral"] = Field(
        ..., description="RSI signal indicating potential reversal points"
    )

    # Volatility
    atr: float = Field(..., description="Average True Range value")
    volatility: Literal["high", "low", "normal"] = Field(
        ..., description="Volatility level of the stock"
    )

    # Summary for the agent to read
    analysis: str = Field(..., description="Summary of the technical analysis for the stock")


class TradeSignal(BaseModel):
    symbol: str = Field(..., description="Stock symbol for the trade signal")
    action: Literal["BUY", "SELL", "HOLD"] = Field(..., description="Recommended action for the stock")
    confidence: float = Field(..., ge=0.0, le=1.0)
    sentiment: SentimentResult = Field(..., description="Sentiment analysis result for the stock")
    technical: TechnicalContext = Field(..., description="Technical analysis context for the stock")
    reasoning: str = Field(..., description="Reasoning behind the trade signal recommendation")
    curr_price: float = Field(..., description="Current price of the stock")
    entry_price: Optional[float] = Field(None, description="Recommended entry price for the trade")
    stop_loss: Optional[float] = Field(None, description="Recommended stop loss price for the trade")
    take_profit: Optional[float] = Field(None, description="Recommended take profit price for the trade")