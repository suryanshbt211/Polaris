from db.database import SessionLocal
from db.models import AuditLog


def save_audit_log(
    submission_id,
    action,
    details
):

    db = SessionLocal()

    row = AuditLog(
        submission_id=submission_id,
        action=action,
        details=str(details)
    )

    db.add(row)

    db.commit()

    db.close()