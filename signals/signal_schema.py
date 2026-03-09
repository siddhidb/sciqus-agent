from pydantic import BaseModel


class CompanySignals(BaseModel):
    hiring_signal: float
    expansion_signal: float
    news_sentiment: str
    tech_maturity: float
    developer_sentiment: float
    funding_signal: float
    market_momentum: float