from sqlalchemy import Column, Integer, String, Text
from db.models import Base

class CourseOutcome(Base):
    __tablename__ = "course_outcomes"

    id = Column(Integer, primary_key=True)

    course_code = Column(String)

    outcome_code = Column(String)

    description = Column(Text)