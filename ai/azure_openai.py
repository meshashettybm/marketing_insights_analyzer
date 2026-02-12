import os
import json
import openai
from dotenv import load_dotenv

# ---------------- LOAD ENV VARIABLES ----------------
load_dotenv()

AZURE_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")

# ---------------- CONFIGURE AZURE OPENAI ----------------
openai.api_type = "azure"
openai.api_base = AZURE_ENDPOINT
openai.api_version = "2023-07-01-preview"
openai.api_key = AZURE_API_KEY


# ---------------- ANALYSIS FUNCTION ----------------
def analyze(text: str):
    response = openai.ChatCompletion.create(
        engine=DEPLOYMENT_NAME,
        messages=[
            {
                "role": "system",
                "content": "You are a marketing insights analyzer. Always return ONLY valid JSON."
            },
            {
                "role": "user",
                "content": f"""
Analyze the following customer feedback and return ONLY valid JSON with:

- sentiment
- key_themes
- complaints
- positive_feedback
- improvement_suggestions

Feedback:
{text}
"""
            }
        ],
        temperature=0.2,
        max_tokens=300
    )

    output_text = response["choices"][0]["message"]["content"]

    return json.loads(output_text)
