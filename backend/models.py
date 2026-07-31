from pydantic import BaseModel


class CorrectnessOutput(BaseModel):
    score: int
    reason: str


class CompletenessOutput(BaseModel):
    score: int
    reason: str


class FinalEvaluation(BaseModel):
    final_score: int
    grade: str
    summary: str