from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Text,
    DateTime,
    ForeignKey
)

from sqlalchemy.orm import declarative_base

from datetime import datetime

Base = declarative_base()


class Submission(Base):

    __tablename__ = "submissions"

    id = Column(Integer, primary_key=True)

    question = Column(Text)
    answer = Column(Text)
    rubric = Column(Text)

    weighted_score = Column(Float)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )


class AgentOutput(Base):

    __tablename__ = "agent_outputs"

    id = Column(Integer, primary_key=True)

    submission_id = Column(
        Integer,
        ForeignKey("submissions.id")
    )

    agent_name = Column(String)

    output = Column(Text)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )


class AuditLog(Base):

    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True)

    submission_id = Column(
        Integer,
        ForeignKey("submissions.id")
    )

    action = Column(String)

    details = Column(Text)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )
class CourseOutcome(Base):

    __tablename__ = "course_outcomes"

    id = Column(Integer, primary_key=True)

    course_code = Column(String)

    outcome_code = Column(String)

    description = Column(Text)
class SyllabusChunk(Base):

    __tablename__ = "syllabus_chunks"

    id = Column(Integer, primary_key=True)

    course_code = Column(String)

    unit_name = Column(String)

    topic = Column(Text)