from llm import ask_gemma
from utils import extract_json


def detect_misconceptions(question_context, answer):

    prompt = f"""
Question Context:
{question_context}

Student Answer:
{answer}

Identify conceptual misconceptions.

If none exist return:

{{
    "misconceptions": []
}}

Return ONLY JSON.
"""

    result = ask_gemma(prompt)

    parsed = extract_json(result)

    if parsed is None:
        return {
            "misconceptions": []
        }

    return parsed