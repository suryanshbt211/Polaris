from llm import ask_gemma

from utils import extract_json
from utils.config import DEBUG


DEFAULT_RUBRIC = {
    "correctness": 40,
    "completeness": 30,
    "understanding": 20,
    "examples": 10
}


def analyze_rubric(rubric):

    # =========================
    # EMPTY RUBRIC
    # =========================

    if not rubric or not rubric.strip():
        return DEFAULT_RUBRIC.copy()

    prompt = f"""
Extract the grading weights from this rubric.

Rubric:
{rubric}

Example:

Input:
Correctness: 40%, Completeness: 30%, Understanding: 20%, Examples: 10%

Output:
{{
    "correctness": 40,
    "completeness": 30,
    "understanding": 20,
    "examples": 10
}}

Rules:
- Return ONLY valid JSON
- All weights must be numeric
- Missing categories must be 0
- Do not explain
"""

    try:

        result = ask_gemma(prompt)

        if DEBUG:
            print("\nRAW RUBRIC OUTPUT:")
            print(result)

        parsed = extract_json(result)

        if DEBUG:
            print("\nPARSED RUBRIC OUTPUT:")
            print(parsed)

        if parsed is None:
            return DEFAULT_RUBRIC.copy()

        normalized = {
            "correctness": float(parsed.get("correctness", 0)),
            "completeness": float(parsed.get("completeness", 0)),
            "understanding": float(parsed.get("understanding", 0)),
            "examples": float(parsed.get("examples", 0))
        }

        total = sum(normalized.values())

        if total <= 0:
            return DEFAULT_RUBRIC.copy()

        # =====================================
        # NORMALIZE TO 100
        # =====================================

        if abs(total - 100) > 0.01:

            normalized = {
                key: round(
                    value * 100 / total,
                    2
                )
                for key, value in normalized.items()
            }

        return normalized

    except Exception as e:

        if DEBUG:
            print("\nRUBRIC AGENT ERROR:")
            print(e)

        return DEFAULT_RUBRIC.copy()