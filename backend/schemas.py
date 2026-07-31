from pydantic import BaseModel
from typing import Optional, List


class EvaluationRequest(BaseModel):

    question: str

    answer: str

    rubric: Optional[str] = ""

    course_code: Optional[str] = ""

    syllabus: Optional[str] = ""

    model_answer: Optional[str] = ""

    policy_document: Optional[str] = ""

    teaching_modules: Optional[str] = ""

    course_outcomes: List[str] = []

    program_outcomes: List[str] = []