from llm import ask_gemma
from utils import extract_json


def analyze_bloom(question_context, answer):

    if not answer or not answer.strip():

        return {
            "remember": 0,
            "understand": 0,
            "apply": 0,
            "analyze": 0,
            "evaluate": 0,
            "create": 0
        }

    prompt = f"""
You are a Bloom's Taxonomy evaluator.

Question Context:
{question_context}

Student Answer:
{answer}

Evaluate the student's cognitive level.

Score each category from 0 to 5.

Return ONLY valid JSON.

{{
    "remember": 0,
    "understand": 0,
    "apply": 0,
    "analyze": 0,
    "evaluate": 0,
    "create": 0
}}
"""

    result = ask_gemma(prompt)

    parsed = extract_json(result)

    if not isinstance(parsed, dict):

        return {
            "remember": 0,
            "understand": 0,
            "apply": 0,
            "analyze": 0,
            "evaluate": 0,
            "create": 0
        }

    return {
        "remember": int(parsed.get("remember", 0)),
        "understand": int(parsed.get("understand", 0)),
        "apply": int(parsed.get("apply", 0)),
        "analyze": int(parsed.get("analyze", 0)),
        "evaluate": int(parsed.get("evaluate", 0)),
        "create": int(parsed.get("create", 0))
    }