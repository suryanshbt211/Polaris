from llm import ask_gemma

from utils.knowledge_builder import build_ground_truth


def evaluate_understanding(
    reference_knowledge,
    teaching_modules,
    answer
):

    if not answer or not answer.strip():

        return """
Understanding Score: 0/10

Reason:
Empty answer submitted.
"""

    ground_truth = build_ground_truth(
        reference_knowledge,
        teaching_modules
    )

    prompt = f"""
You are a university-level conceptual understanding evaluator.

Evaluate the DEPTH OF UNDERSTANDING demonstrated by the student.

IMPORTANT:

1. Teaching Modules are the PRIMARY source.
2. Reference Knowledge is the SECONDARY source.
3. Focus on conceptual understanding.
4. Do NOT evaluate completeness.
5. Do NOT evaluate writing quality.
6. Do NOT evaluate grammar.

REFERENCE MATERIAL

{ground_truth}

STUDENT ANSWER

{answer}

Evaluate:

- Conceptual understanding
- Cause-effect reasoning
- Relationships between concepts
- Ability to explain why concepts work
- Depth of explanation

SCORING GUIDE

10 = Expert-level understanding
8-9 = Strong understanding
6-7 = Moderate understanding
3-5 = Surface-level understanding
0-2 = Little understanding

Return EXACTLY:

Understanding Score: X/10

Reason:
- Demonstrated Understanding:
...
- Missing Understanding:
...
- Conceptual Gaps:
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
Understanding Score: 0/10

Reason:
Understanding evaluation failed.
"""