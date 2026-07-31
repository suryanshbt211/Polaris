from typing import TypedDict


class PolarisState(TypedDict, total=False):

    # =========================
    # INPUTS
    # =========================
    question: str
    answer: str
    rubric: str

    course_code: str

    syllabus: str
    model_answer: str
    policy_analysis: dict
    parsed_syllabus: dict

    # =========================
    # COURSE OUTCOMES
    # =========================
    course_outcomes: list

    # =========================
    # CONTEXT AGENTS
    # =========================
    question_analysis: dict
    rubric_analysis: dict

    reference_knowledge: dict
    policy_analysis: dict

    # =========================
    # EVIDENCE & LEARNING ANALYSIS
    # =========================
    evidence: dict
    misconceptions: dict

    bloom_analysis: dict
    outcome_analysis: dict
    policy_analysis: dict

    # =========================
    # EVALUATION AGENTS
    # =========================
    correctness: str
    completeness: str
    understanding: str
    examples: str

    # =========================
    # NUMERIC SCORES
    # =========================
    correctness_score: float
    completeness_score: float
    understanding_score: float
    examples_score: float

    # =========================
    # AGGREGATED SCORING
    # =========================
    weighted_score: float

    # =========================
    # FINAL OUTPUT
    # =========================
    final_evaluation: dict