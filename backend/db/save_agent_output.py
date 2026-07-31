from db.database import SessionLocal
from db.models import AgentOutput


def save_agent_output(
    submission_id,
    agent_name,
    output
):

    db = SessionLocal()

    row = AgentOutput(
        submission_id=submission_id,
        agent_name=agent_name,
        output=str(output)
    )

    db.add(row)

    db.commit()

    db.close()