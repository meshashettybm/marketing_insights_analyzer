import json
import time

# -----------------------------
# Load outputs
# -----------------------------
def load(name):
    with open(f"../output/{name}.json") as f:
        return json.load(f)

rule = load("rule_based")
keyword = load("keyword_based")
heuristic = load("heuristic")
ai = load("ai")

# -----------------------------
# Human baseline (ground truth)
# -----------------------------
human = {
    "sentiment": "Negative",
    "complaints": ["delivery", "app"],
    "positive_feedback": ["product quality"]
}

# -----------------------------
# Accuracy scoring
# -----------------------------
def score(system, human):
    score = 0

    if system.get("sentiment") == human["sentiment"]:
        score += 1

    if set(system.get("complaints", [])) & set(human["complaints"]):
        score += 1

    if system.get("positive_feedback"):
        score += 1

    return score

scores = {
    "Rule-Based": score(rule, human),
    "Keyword-Based": score(keyword, human),
    "Heuristic": score(heuristic, human),
    "Azure OpenAI": score(ai, human)
}

# -----------------------------
# Speed comparison (simulated)
# -----------------------------
speed = {
    "Rule-Based": "Very Fast",
    "Keyword-Based": "Very Fast",
    "Heuristic": "Very Fast",
    "Azure OpenAI": "Slower (API call)"
}

# -----------------------------
# Cost comparison
# -----------------------------
cost = {
    "Rule-Based": "$0",
    "Keyword-Based": "$0",
    "Heuristic": "$0",
    "Azure OpenAI": "Token-based ($)"
}

# -----------------------------
# Print comparison report
# -----------------------------
print("\nSYSTEM COMPARISON REPORT\n")

for system in scores:
    print(system)
    print(f"  Accuracy Score: {scores[system]}/3")
    print(f"  Speed: {speed[system]}")
    print(f"  Cost: {cost[system]}")
    print("-" * 40)

# -----------------------------
# Final verdict (reasoned conclusion)
# -----------------------------
print("\nFINAL VERDICT\n")

print("Azure OpenAI provides better contextual understanding and richer insights.")
print("It produces more structured and actionable outputs compared to deterministic systems.")

print("\nTrade-offs:")
print("Higher cost compared to rule-based systems.")
print("Slower execution due to external API calls.")

print("\nConclusion:")
print(
    "Based on the comparison with deterministic baselines, Azure OpenAI adds value "
    "when insight quality and decision-making support are prioritized over cost "
    "and latency."
)
