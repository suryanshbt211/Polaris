from llm import ask_gemma
from utils import extract_json


def analyze_question(question):

    prompt = f"""
Analyze the following academic question.

Question:
{question}

Return ONLY JSON.

{{
    "topic": "",
    "concepts": [],
    "expected_skill": "",
    "difficulty": ""
}}
"""

    result = ask_gemma(prompt)

    parsed = extract_json(result)

    if parsed is None:
        return {
            "topic": "Unknown",
            "concepts": [],
            "expected_skill": "Unknown",
            "difficulty": "Unknown"
        }

    return parsed