import json
from baselines.rule_based import analyze as rule
from baselines.keyword_based import analyze as keyword
from baselines.heuristic import analyze as heuristic
from ai.azure_openai import analyze as ai

# Read feedback 
with open("data/feedback.txt") as f:
    feedback = f.read()

# Run baselines 
results = {
    "rule_based": rule(feedback),
    "keyword_based": keyword(feedback),
    "heuristic": heuristic(feedback),
    "ai": ai(feedback)
}

# Save outputs 
for name, result in results.items():
    with open(f"output/{name}.json", "w") as f:
        json.dump(result, f, indent=4)
print(" Assignment executed successfully")