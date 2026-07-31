from langgraph.graph import StateGraph, START, END

from graph_state import PolarisState
from utils.scoring_engine import finalize_score
from agents.question import analyze_question
from agents.reference import build_reference_knowledge
from agents.rubric import analyze_rubric
from agents.evidence import extract_evidence
from agents.misconception import detect_misconceptions
from agents.bloom import analyze_bloom
from agents.outcome import analyze_outcomes
from agents.policy import evaluate_policy

from db.get_course_outcomes import get_course_outcomes

from vector_store import retrieve

from agents.correctness import evaluate_correctness
from agents.completeness import evaluate_completeness
from agents.understanding import evaluate_understanding
from agents.examples import evaluate_examples

from agents.judge import judge

from score_utils import extract_score


# =========================
# QUESTION AGENT
# =========================

def question_node(state: PolarisState):

    state["question_analysis"] = analyze_question(
        state["question"]
    )

    return state


# =========================
# COURSE OUTCOME AGENT
# =========================

def course_outcome_node(state: PolarisState):

    course_code = state.get("course_code", "")

    state["course_outcomes"] = get_course_outcomes(
        course_code
    )

    return state


# =========================
# REFERENCE AGENT
# =========================

def reference_node(state: PolarisState):

    state["reference_knowledge"] = build_reference_knowledge(
        question=state["question"],
        rubric=state.get("rubric", ""),
        syllabus=state.get("syllabus", ""),
        course_outcomes=state.get("course_outcomes", ""),
        model_answer=state.get("model_answer", "")
    )

    return state


# =========================
# POLICY AGENT
# =========================

def policy_node(state: PolarisState):

    syllabus_context = retrieve(
        state["question"]
    )

    state["policy_analysis"] = evaluate_policy(
        state["answer"],
        syllabus_context
    )

    return state


# =========================
# RUBRIC AGENT
# =========================

def rubric_node(state: PolarisState):

    state["rubric_analysis"] = analyze_rubric(
        state["rubric"]
    )

    return state


# =========================
# EVIDENCE AGENT
# =========================

def evidence_node(state: PolarisState):

    state["evidence"] = extract_evidence(
        state["question_analysis"],
        state["answer"]
    )

    return state


# =========================
# MISCONCEPTION AGENT
# =========================

def misconception_node(state: PolarisState):

    state["misconceptions"] = detect_misconceptions(
        state["question_analysis"],
        state["answer"]
    )

    return state


# =========================
# BLOOM AGENT
# =========================

def bloom_node(state: PolarisState):

    state["bloom_analysis"] = analyze_bloom(
        state["question_analysis"],
        state["answer"]
    )

    return state


# =========================
# OUTCOME AGENT
# =========================

def outcome_node(state: PolarisState):

    state["outcome_analysis"] = analyze_outcomes(
        state["question_analysis"],
        state["answer"],
        state["course_outcomes"]
    )

    return state


# =========================
# CORRECTNESS AGENT
# =========================

def correctness_node(state: PolarisState):

    state["correctness"] = evaluate_correctness(
    state["reference_knowledge"],
    state.get(
        "teaching_modules",
        ""
    ),
    state["answer"]
    )

    return state


# =========================
# COMPLETENESS AGENT
# =========================


def completeness_node(state: PolarisState):

    state["completeness"] = evaluate_completeness(
        state["reference_knowledge"],
        state.get(
            "teaching_modules",
            ""
        ),
        state["answer"]
    )

    return state


# =========================
# UNDERSTANDING AGENT
# =========================

def understanding_node(state: PolarisState):

    state["understanding"] = evaluate_understanding(
        state["reference_knowledge"],
        state.get(
            "teaching_modules",
            ""
        ),
        state["answer"]
    )

    return state


# =========================
# EXAMPLES AGENT
# =========================

def examples_node(state: PolarisState):

    state["examples"] = evaluate_examples(
        state["reference_knowledge"],
        state.get(
            "teaching_modules",
            ""
        ),
        state["answer"]
    )

    return state

# =========================
# SCORE AGENT
# =========================

# =========================
# SCORE AGENT
# =========================

def score_node(state: PolarisState):

    state["correctness_score"] = extract_score(
        state["correctness"]
    )

    state["completeness_score"] = extract_score(
        state["completeness"]
    )

    state["understanding_score"] = extract_score(
        state["understanding"]
    )

    state["examples_score"] = extract_score(
        state["examples"]
    )

    rubric = state.get(
        "rubric_analysis",
        {
            "correctness": 40,
            "completeness": 30,
            "understanding": 20,
            "examples": 10
        }
    )

    state["weighted_score"] = (
        state["correctness_score"] * rubric.get("correctness", 0)
        + state["completeness_score"] * rubric.get("completeness", 0)
        + state["understanding_score"] * rubric.get("understanding", 0)
        + state["examples_score"] * rubric.get("examples", 0)
    ) / 100

    state["weighted_score"] = finalize_score(
        state["weighted_score"],
        state["answer"],
        state.get(
            "policy_analysis",
            {}
        )
    )

    return state

# =========================
# JUDGE AGENT
# =========================

def judge_node(state):

    state["final_evaluation"] = judge(
        state["correctness"],
        state["completeness"],
        state["understanding"],
        state["examples"],
        state["weighted_score"]
    )

    return state


# =========================
# GRAPH
# =========================

graph_builder = StateGraph(
    PolarisState
)

graph_builder.add_node(
    "question_agent",
    question_node
)

graph_builder.add_node(
    "rubric_agent",
    rubric_node
)

graph_builder.add_node(
    "course_outcome_agent",
    course_outcome_node
)

graph_builder.add_node(
    "reference_agent",
    reference_node
)

graph_builder.add_node(
    "policy_agent",
    policy_node
)

graph_builder.add_node(
    "evidence_agent",
    evidence_node
)

graph_builder.add_node(
    "misconception_agent",
    misconception_node
)

graph_builder.add_node(
    "bloom_agent",
    bloom_node
)

graph_builder.add_node(
    "outcome_agent",
    outcome_node
)

graph_builder.add_node(
    "correctness_agent",
    correctness_node
)

graph_builder.add_node(
    "completeness_agent",
    completeness_node
)

graph_builder.add_node(
    "understanding_agent",
    understanding_node
)

graph_builder.add_node(
    "examples_agent",
    examples_node
)

graph_builder.add_node(
    "score_agent",
    score_node
)

graph_builder.add_node(
    "judge_agent",
    judge_node
)


# =========================
# FLOW
# =========================

graph_builder.add_edge(
    START,
    "question_agent"
)

graph_builder.add_edge(
    "question_agent",
    "rubric_agent"
)

graph_builder.add_edge(
    "rubric_agent",
    "course_outcome_agent"
)

graph_builder.add_edge(
    "course_outcome_agent",
    "reference_agent"
)

graph_builder.add_edge(
    "reference_agent",
    "policy_agent"
)

graph_builder.add_edge(
    "policy_agent",
    "evidence_agent"
)

graph_builder.add_edge(
    "evidence_agent",
    "misconception_agent"
)

graph_builder.add_edge(
    "misconception_agent",
    "bloom_agent"
)

graph_builder.add_edge(
    "bloom_agent",
    "outcome_agent"
)

graph_builder.add_edge(
    "outcome_agent",
    "correctness_agent"
)

graph_builder.add_edge(
    "correctness_agent",
    "completeness_agent"
)

graph_builder.add_edge(
    "completeness_agent",
    "understanding_agent"
)

graph_builder.add_edge(
    "understanding_agent",
    "examples_agent"
)

graph_builder.add_edge(
    "examples_agent",
    "score_agent"
)

graph_builder.add_edge(
    "score_agent",
    "judge_agent"
)

graph_builder.add_edge(
    "judge_agent",
    END
)

evaluation_graph = graph_builder.compile()