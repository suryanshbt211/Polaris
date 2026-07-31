from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import time

from schemas import EvaluationRequest
from workflows.evaluation_graph import evaluation_graph

from db.save_submission import save_submission
from db.save_agent_output import save_agent_output
from db.save_audit_log import save_audit_log


app = FastAPI(
    title="POLARIS",
    description="Policy-Grounded Outcome-Aware Multi-Agent Evaluation System",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/")
def root():

    return {
        "status": "POLARIS Running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.post("/evaluate")
def evaluate(req: EvaluationRequest):

    state = {

        "question": req.question,

        "answer": req.answer,

        "rubric": req.rubric or "",

        "course_code": req.course_code or "",

        "syllabus": req.syllabus or "",

        "model_answer": req.model_answer or "",
        "teaching_modules":req.teaching_modules or ""
    

    }

    start_time = time.time()

    # ===================================
    # RUN GRAPH
    # ===================================

    try:

        result = evaluation_graph.invoke(
            state
        )

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }

    execution_time = round(
        time.time() - start_time,
        2
    )

    # ===================================
    # SAVE SUBMISSION
    # ===================================

    submission_id = None

    try:

        submission_id = save_submission(
            question=req.question,
            answer=req.answer,
            rubric=req.rubric or "",
            weighted_score=result.get(
                "weighted_score",
                0
            )
        )

    except Exception as e:

        print("SAVE SUBMISSION ERROR:", e)

    # ===================================
    # SAVE AGENT OUTPUTS
    # ===================================

    try:

        if submission_id:

            save_agent_output(
                submission_id,
                "question_agent",
                str(result.get("question_analysis", ""))
            )

            save_agent_output(
                submission_id,
                "rubric_agent",
                str(result.get("rubric_analysis", ""))
            )

            save_agent_output(
                submission_id,
                "course_outcome_agent",
                str(result.get("course_outcomes", ""))
            )

            save_agent_output(
                submission_id,
                "reference_agent",
                str(result.get("reference_knowledge", ""))
            )

            save_agent_output(
                submission_id,
                "policy_agent",
                str(result.get("policy_analysis", ""))
            )

            save_agent_output(
                submission_id,
                "evidence_agent",
                str(result.get("evidence", ""))
            )

            save_agent_output(
                submission_id,
                "misconception_agent",
                str(result.get("misconceptions", ""))
            )

            save_agent_output(
                submission_id,
                "bloom_agent",
                str(result.get("bloom_analysis", ""))
            )

            save_agent_output(
                submission_id,
                "outcome_agent",
                str(result.get("outcome_analysis", ""))
            )

            save_agent_output(
                submission_id,
                "correctness_agent",
                str(result.get("correctness", ""))
            )

            save_agent_output(
                submission_id,
                "completeness_agent",
                str(result.get("completeness", ""))
            )

            save_agent_output(
                submission_id,
                "understanding_agent",
                str(result.get("understanding", ""))
            )

            save_agent_output(
                submission_id,
                "examples_agent",
                str(result.get("examples", ""))
            )

            save_agent_output(
                submission_id,
                "judge_agent",
                str(result.get("final_evaluation", ""))
            )

    except Exception as e:

        print("SAVE AGENT OUTPUT ERROR:", e)

    # ===================================
    # SAVE AUDIT LOG
    # ===================================

    try:

        if submission_id:

            save_audit_log(
                submission_id,
                "evaluation_completed",
                f"Score={result.get('weighted_score', 0)}"
            )

    except Exception as e:

        print("AUDIT LOG ERROR:", e)

    # ===================================
    # RESPONSE
    # ===================================

    return {

        "status": "success",

        "submission_id": submission_id,

        "execution_time_seconds":
            execution_time,

        "weighted_score":
            result.get("weighted_score", 0),

        "final_evaluation":
            result.get(
                "final_evaluation",
                {
                    "final_score": 0,
                    "grade": "Failed",
                    "summary": "Evaluation unavailable."
                }
            ),

        "audit_trail": {

            "correctness_score":
                result.get("correctness_score", 0),

            "completeness_score":
                result.get("completeness_score", 0),

            "understanding_score":
                result.get("understanding_score", 0),

            "examples_score":
                result.get("examples_score", 0),

            "bloom_analysis":
                result.get("bloom_analysis", {}),

            "outcome_analysis":
                result.get("outcome_analysis", {}),

            "misconceptions":
                result.get("misconceptions", {}),

            "policy_analysis":
                result.get("policy_analysis", {})
        }
    }