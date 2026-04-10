from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
import crud, schemas

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create
@app.post("/leave")
def apply_leave(leave: schemas.LeaveCreate, db: Session = Depends(get_db)):
    return crud.create_leave(db, leave)

# Read
@app.get("/leave")
def view_leaves(db: Session = Depends(get_db)):
    return crud.get_leaves(db)

# Update
@app.put("/leave/update/{id}")
def update_leave(id: int, leave: schemas.LeaveCreate, db: Session = Depends(get_db)):
    return crud.update_leave(db, id, leave.dict())

# Delete
@app.delete("/leave/{id}")
def delete_leave(id: int, db: Session = Depends(get_db)):
    return crud.delete_leave(db, id)

# Approve / Reject
@app.put("/leave/{id}")
def approve_reject(id: int, status: str, db: Session = Depends(get_db)):
    return crud.update_status(db, id, status)