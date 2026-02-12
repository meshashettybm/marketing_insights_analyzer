def analyze(text):
    score = 0

    if "late" in text: score -= 2
    if "crash" in text: score -= 2
    if "good" in text: score += 1

    sentiment = "Negative" if score < 0 else "Neutral"

    return {
        "baseline": "Heuristic",
        "sentiment": sentiment,
        "score": score
    }