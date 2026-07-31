from llm import ask_gemma

from utils.knowledge_builder import build_ground_truth


def evaluate_examples(
    reference_knowledge,
    teaching_modules,
    answer
):

    if not answer or not answer.strip():

        return """
Examples Score: 0/10

Reason:
Empty answer submitted.
"""

    ground_truth = build_ground_truth(
        reference_knowledge,
        teaching_modules
    )

    prompt = f"""
You are a strict academic evaluator.

Evaluate ONLY the quality of examples and supporting evidence.

REFERENCE MATERIAL

{ground_truth}

STUDENT ANSWER

{answer}

Check for:

1. Examples
2. Real-world applications
3. Diagrams
4. Equations
5. Supporting evidence
6. Illustrations
7. Case studies

SCORING GUIDE

0-2:
No examples or supporting evidence.

3-5:
Minimal examples with limited relevance.

6-8:
Relevant examples supporting most concepts.

9-10:
Strong, accurate, diverse examples that significantly improve understanding.

Return EXACTLY:

Examples Score: X/10

Reason:
- Present Examples:
...
- Missing Examples:
...
- Relevance:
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
Examples Score: 0/10

Reason:
Examples evaluation failed.
"""