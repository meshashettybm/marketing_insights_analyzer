def analyze(text):
    keywords = ["late", "crash", "expensive"]
    found = []

    for word in keywords:
        if word in text.lower():
            found.append(word)

    sentiment = "Negative" if found else "Neutral"

    return {
        "baseline": "Keyword-Based",
        "sentiment": sentiment,
        "complaints": found,
        "key_themes": list(set(found))
    }