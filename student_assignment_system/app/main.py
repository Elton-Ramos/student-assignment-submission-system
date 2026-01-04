from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import SessionLocal, engine
from . import models, schemas

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Assignment Submission System")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/students/")
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    new_student = models.Student(**student.dict())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


@app.post("/teachers/")
def create_teacher(teacher: schemas.TeacherCreate, db: Session = Depends(get_db)):
    new_teacher = models.Teacher(**teacher.dict())
    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)
    return new_teacher


@app.post("/assignments/")
def submit_assignment(
    assignment: schemas.AssignmentCreate,
    db: Session = Depends(get_db)
):
    new_assignment = models.Assignment(**assignment.dict())
    db.add(new_assignment)
    db.commit()
    db.refresh(new_assignment)
    return new_assignment


@app.get("/assignments/")
def list_assignments(db: Session = Depends(get_db)):
    return db.query(models.Assignment).all()


@app.post("/assignments/{assignment_id}/comment")
def add_comment(
    assignment_id: int,
    comment: schemas.CommentCreate,
    db: Session = Depends(get_db)
):
    new_comment = models.Comment(
        assignment_id=assignment_id,
        teacher_name=comment.teacher_name,
        content=comment.content
    )
    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)
    return new_comment
