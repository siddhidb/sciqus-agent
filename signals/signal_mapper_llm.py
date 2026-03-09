from langchain_groq import ChatGroq
import os

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama3-70b-8192"
)

def map_signals_llm(evidence):

    prompt = f"""
You are a company intelligence system.

From this evidence determine signals:

Signals:
- hiring_signal
- expansion_signal
- news_sentiment
- developer_sentiment

Evidence:
{evidence}

Return JSON only.
"""

    response = llm.invoke(prompt)

    return response.content