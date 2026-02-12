def analyze(text):
    text = text.lower()

    if "late" in text or "crash" in text:
        sentiment = "Negative"
    elif "good" in text:
        sentiment = "Positive"
    else:
        sentiment = "Neutral"

    return {
        "baseline": "Rule-Based",
        "sentiment": sentiment,
        "complaints": ["delivery", "app"] if sentiment == "Negative"
        else [],
        "improvement_suggestions": []
    }

