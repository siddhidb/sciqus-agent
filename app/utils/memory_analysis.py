def analyze_trend(previous_runs):
    if len(previous_runs) < 2:
        return {
            "hiring_change": 0,
            "sentiment_change": 0,
            "note": "Not enough historical data"
        }

    latest = previous_runs[0]
    previous = previous_runs[1]

    hiring_change = latest[1] - previous[1]
    sentiment_change = latest[2] - previous[2]

    return {
        "hiring_change": hiring_change,
        "sentiment_change": sentiment_change,
        "note": "Trend calculated"
    }
