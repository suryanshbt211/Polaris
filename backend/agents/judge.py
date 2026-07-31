from llm import ask_gemma


def score_to_grade(score):

    if score >= 9:
        return "Outstanding"

    elif score >= 8:
        return "Excellent"

    elif score >= 7:
        return "Good"

    elif score >= 6:
        return "Satisfactory"

    elif score >= 5:
        return "Needs Improvement"

    return "Failed"


def generate_summary(
    correctness,
    completeness,
    understanding,
    examples,
    score,
    grade
):

    prompt = f"""
You are an academic evaluator.

The FINAL SCORE and GRADE are already fixed.

Score:
{round(score, 2)}

Grade:
{grade}

Correctness:
{correctness}

Completeness:
{completeness}

Understanding:
{understanding}

Examples:
{examples}

Write a concise evaluation summary.

Rules:
- 2 to 4 sentences only
- Must be consistent with the score
- Must be consistent with the grade
- Do not mention any score numbers
- Do not recalculate anything
"""

    try:

        result = ask_gemma(prompt)

        if result and len(result.strip()) > 20:
            return result.strip()

    except Exception:
        pass

    return f"The submission achieved a grade of {grade}. Automatic evaluation summary generated."


def judge(
    correctness,
    completeness,
    understanding,
    examples,
    weighted_score
):

    score = round(float(weighted_score), 2)

    grade = score_to_grade(score)

    summary = generate_summary(
        correctness,
        completeness,
        understanding,
        examples,
        score,
        grade
    )

    return {
        "final_score": score,
        "grade": grade,
        "summary": summary
    }