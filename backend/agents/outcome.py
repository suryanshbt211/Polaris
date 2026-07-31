from llm import ask_gemma
from utils import extract_json


def analyze_outcomes(
    question_context,
    answer,
    course_outcomes
):

    # Empty answer
    if not answer.strip():

        return {}

    prompt = f"""
You are an Outcome Attainment Evaluator.

Question Context:
{question_context}

Student Answer:
{answer}

Course Outcomes:
{course_outcomes}

Evaluate how well the student's answer satisfies each listed course outcome.

Scoring:
0 = Not attained
1 = Low attainment
2 = Partial attainment
3 = Moderate attainment
4 = High attainment
5 = Fully attained

Return ONLY valid JSON.

Example:

{{
    "CO1": 3,
    "CO2": 5,
    "CO3": 2
}}
"""

    result = ask_gemma(prompt)

    parsed = extract_json(result)

    if parsed is None:

        return {}

    # safety cleanup
    cleaned = {}

    for key, value in parsed.items():

        try:

            score = int(value)

            if score < 0:
                score = 0

            if score > 5:
                score = 5

            cleaned[key] = score

        except:

            cleaned[key] = 0

    return cleaned