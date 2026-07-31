from llm import ask_gemma

from utils.knowledge_builder import build_ground_truth


def evaluate_completeness(
    reference_knowledge,
    teaching_modules,
    answer
):

    # =========================
    # EMPTY ANSWER
    # =========================

    if not answer or not answer.strip():

        return """
Completeness Score: 0/10

Reason:
Empty answer submitted.
"""

    ground_truth = build_ground_truth(
        reference_knowledge,
        teaching_modules
    )

    prompt = f"""
You are a strict university examiner.

Evaluate ONLY completeness.

IMPORTANT:

1. Teaching Modules are the PRIMARY source.
2. Reference Knowledge is the SECONDARY source.
3. Determine whether the student covered all required concepts.
4. Do NOT evaluate factual correctness.
5. Focus only on coverage.

REFERENCE MATERIAL

{ground_truth}

STUDENT ANSWER

{answer}

SCORING GUIDE

10 = Complete coverage
8-9 = Nearly complete
6-7 = Moderate coverage
3-5 = Many missing areas
0-2 = Very incomplete

Return EXACTLY:

Completeness Score: X/10

Reason:
- Covered Concepts:
...
- Missing Concepts:
...
- Coverage Analysis:
...
"""

    try:

        result = ask_gemma(prompt)

        if result and len(result.strip()) > 10:
            return result

    except Exception:
        pass

    return """
Completeness Score: 0/10

Reason:
Completeness evaluation failed.
"""