from llm import ask_gemma

from utils import extract_json
from utils.config import DEBUG


def build_reference_knowledge(
    question,
    rubric="",
    syllabus="",
    course_outcomes="",
    model_answer=""
):

    # =========================
    # EMPTY QUESTION HANDLING
    # =========================

    if not question or not question.strip():

        return {
            "topic": "",
            "key_concepts": [],
            "expected_points": [],
            "skills": [],
            "bloom_level": "",
            "course_outcomes": [],
            "ideal_answer_summary": ""
        }

    prompt = f"""
You are an expert university examiner.

Build the ideal knowledge structure expected in a student's answer.

Question:
{question}

Rubric:
{rubric}

Syllabus:
{syllabus}

Course Outcomes:
{course_outcomes}

Model Answer:
{model_answer if model_answer else "Not Provided"}

Return ONLY valid JSON.

{{
    "topic": "",
    "key_concepts": [],
    "expected_points": [],
    "skills": [],
    "bloom_level": "",
    "course_outcomes": [],
    "ideal_answer_summary": ""
}}
"""

    try:

        result = ask_gemma(prompt)

        if DEBUG:
            print("\nRAW REFERENCE OUTPUT:")
            print(result)

        parsed = extract_json(result)

        if DEBUG:
            print("\nPARSED REFERENCE OUTPUT:")
            print(parsed)

        if not parsed:
            raise ValueError(
                "JSON parsing failed"
            )

        return parsed

    except Exception as e:

        if DEBUG:
            print("\nREFERENCE AGENT ERROR:")
            print(e)

        return {
            "topic": "",
            "key_concepts": [],
            "expected_points": [],
            "skills": [],
            "bloom_level": "",
            "course_outcomes": [],
            "ideal_answer_summary": ""
        }