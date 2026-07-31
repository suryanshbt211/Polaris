from llm import ask_gemma
from utils import extract_json


def evaluate_policy(
    answer,
    syllabus_context
):

    # =========================
    # EMPTY ANSWER
    # =========================

    if not answer.strip():

        return {
            "alignment_score": 0.0,
            "covered_topics": [],
            "missing_topics": [],
            "policy_feedback": "Empty answer submitted."
        }

    prompt = f"""
You are a syllabus compliance evaluator.

Syllabus Topics:

{syllabus_context}

Student Answer:

{answer}

Tasks:

1. Identify syllabus topics covered.
2. Identify syllabus topics missing.
3. Evaluate overall syllabus alignment.

Alignment Scale:

0.0 = No alignment
0.2 = Very poor alignment
0.4 = Partial alignment
0.6 = Moderate alignment
0.8 = Good alignment
1.0 = Full alignment

Return ONLY valid JSON.

{{
    "alignment_score": 0.0,
    "covered_topics": [],
    "missing_topics": [],
    "policy_feedback": ""
}}
"""

    result = ask_gemma(prompt)

    parsed = extract_json(result)

    if parsed is None:

        return {
            "alignment_score": 0.0,
            "covered_topics": [],
            "missing_topics": [],
            "policy_feedback": "Policy evaluation failed."
        }

    try:

        alignment_score = float(
            parsed.get(
                "alignment_score",
                0.0
            )
        )

        alignment_score = max(
            0.0,
            min(
                1.0,
                alignment_score
            )
        )

    except Exception:

        alignment_score = 0.0

    return {
        "alignment_score": alignment_score,
        "covered_topics": parsed.get(
            "covered_topics",
            []
        ),
        "missing_topics": parsed.get(
            "missing_topics",
            []
        ),
        "policy_feedback": parsed.get(
            "policy_feedback",
            ""
        )
    }