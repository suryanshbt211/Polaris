from db.save_submission import save_submission

submission_id = save_submission(
    question="Explain backpropagation",
    answer="Uses gradients",
    rubric="Correctness 40%",
    weighted_score=8.5
)

print(submission_id)