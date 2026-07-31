from db.database import SessionLocal
from db.models import Submission


def save_submission(
    question,
    answer,
    rubric,
    weighted_score
):

    db = SessionLocal()

    submission = Submission(
        question=question,
        answer=answer,
        rubric=rubric,
        weighted_score=weighted_score
    )

    db.add(submission)

    db.commit()

    db.refresh(submission)

    submission_id = submission.id

    db.close()

    return submission_id