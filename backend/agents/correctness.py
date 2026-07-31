from llm import ask_gemma

from utils.knowledge_builder import build_ground_truth


def evaluate_correctness(
    reference_knowledge,
    teaching_modules,
    answer
):

    # =========================
    # EMPTY ANSWER
    # =========================

    if not answer or not answer.strip():

        return """
Correctness Score: 0/10

Reason:
Empty answer submitted.
"""

    # =========================
    # BUILD KNOWLEDGE BASE
    # =========================

    ground_truth = build_ground_truth(
        reference_knowledge,
        teaching_modules
    )

    prompt = f"""
You are a strict university examiner.

Evaluate ONLY factual correctness.

IMPORTANT:

1. Teaching Modules are the PRIMARY source of truth.
2. Reference Knowledge is the SECONDARY source.
3. Compare the student answer against BOTH.
4. Identify:
   - Correct concepts
   - Incorrect concepts
   - Missing concepts
5. Justify the score using evidence.

REFERENCE MATERIAL

{ground_truth}

STUDENT ANSWER

{answer}

SCORING GUIDE

10 = Fully correct and aligned
8-9 = Mostly correct with minor omissions
6-7 = Partially correct with some gaps
3-5 = Significant factual gaps
0-2 = Mostly incorrect

Return EXACTLY:

Correctness Score: X/10

Reason:
- Correct Concepts:
...
- Missing Concepts:
...
- Incorrect Concepts:
...
- Final Justification:
...
"""

    try:

        result = ask_gemma(prompt)

        if result and len(result.strip()) > 10:
            return result

    except Exception:
        pass

    return """
Correctness Score: 0/10

Reason:
Correctness evaluation failed.
"""