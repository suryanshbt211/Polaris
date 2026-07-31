def compute_policy_alignment(policy_analysis):

    covered = len(
        policy_analysis.get(
            "covered_topics",
            []
        )
    )

    missing = len(
        policy_analysis.get(
            "missing_topics",
            []
        )
    )

    total = covered + missing

    if total == 0:
        return 1.0

    return covered / total


def apply_policy_penalty(
    score,
    policy_analysis
):

    alignment = compute_policy_alignment(
        policy_analysis
    )

    return score * (
        0.5 + 0.5 * alignment
    )


def apply_short_answer_cap(
    score,
    answer
):

    word_count = len(
        answer.split()
    )

    if word_count < 5:
        return min(score, 1)

    if word_count < 15:
        return min(score, 3)

    return score


def finalize_score(
    score,
    answer,
    policy_analysis
):

    score = apply_policy_penalty(
        score,
        policy_analysis
    )

    score = apply_short_answer_cap(
        score,
        answer
    )

    return max(
        0,
        min(
            10,
            round(score, 2)
        )
    )