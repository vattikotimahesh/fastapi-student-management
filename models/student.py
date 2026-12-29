from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String, Float
from db import Base
from sqlalchemy import CheckConstraint

class Student(Base):
    __tablename__="students"
    student_id:Mapped[int]=mapped_column(
        Integer,primary_key=True
    )
    name:Mapped[str]=mapped_column(
        String(30),nullable=False
    )
    marks:Mapped[float]=mapped_column(
        Float,nullable=False
    )
    grade:Mapped[str]=mapped_column(
        String(4),nullable=False
    )
    
    __table_args__ = (
    CheckConstraint(
        "marks >= 0 AND marks <= 100",
        name="check_student_marks"
    ),

    CheckConstraint(
    
    "student_id > 0",
    name="check_student_id"

    ),
)