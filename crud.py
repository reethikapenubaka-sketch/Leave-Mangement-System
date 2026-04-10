from sqlalchemy.orm import Session
import models

def create_leave(db: Session, leave):
    db_leave = models.Leave(**leave.dict())
    db.add(db_leave)
    db.commit()
    db.refresh(db_leave)
    return db_leave

from sqlalchemy.orm import Session
import models
from datetime import date

# Create Leave with validations
def create_leave(db: Session, leave):
    # ❌ Past date check
    if leave.start_date < date.today():
        return {"error": "Cannot apply leave for past dates"}

    # ❌ Overlapping check
    existing = db.query(models.Leave).filter(
        models.Leave.employee_id == leave.employee_id,
        models.Leave.start_date <= leave.end_date,
        models.Leave.end_date >= leave.start_date
    ).first()

    if existing:
        return {"error": "Leave dates overlap with existing leave"}

    db_leave = models.Leave(**leave.dict())
    db.add(db_leave)
    db.commit()
    db.refresh(db_leave)
    return db_leave


# Get all leaves
def get_leaves(db: Session):
    return db.query(models.Leave).all()


# Update Leave (only Pending)
def update_leave(db: Session, leave_id, data):
    leave = db.query(models.Leave).filter(models.Leave.id == leave_id).first()

    if leave.status != "Pending":
        return {"error": "Only pending leaves can be updated"}

    for key, value in data.items():
        setattr(leave, key, value)

    db.commit()
    return leave


# Delete Leave (only Pending)
def delete_leave(db: Session, leave_id):
    leave = db.query(models.Leave).filter(models.Leave.id == leave_id).first()

    if leave.status != "Pending":
        return {"error": "Only pending leaves can be deleted"}

    db.delete(leave)
    db.commit()
    return {"message": "Deleted successfully"}


# Approve/Reject
def update_status(db: Session, leave_id, status):
    leave = db.query(models.Leave).filter(models.Leave.id == leave_id).first()
    leave.status = status
    db.commit()
    return leave