from db.database import SessionLocal
from db.models import CourseOutcome


def get_course_outcomes(course_code):

    db = SessionLocal()

    outcomes = (
        db.query(CourseOutcome)
        .filter(
            CourseOutcome.course_code == course_code
        )
        .all()
    )

    db.close()

    return [
        {
            "code": o.outcome_code,
            "description": o.description
        }
        for o in outcomes
    ]