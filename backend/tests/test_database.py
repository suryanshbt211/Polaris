from db.database import SessionLocal
from db.models import (
    Submission,
    AgentOutput,
    AuditLog
)

db = SessionLocal()

print("\nSUBMISSIONS")
print(
    db.query(Submission).count()
)

print("\nAGENT OUTPUTS")
print(
    db.query(AgentOutput).count()
)

print("\nAUDIT LOGS")
print(
    db.query(AuditLog).count()
)

db.close()