from models.student import Student
from schemas.student import StudentResponse
from services.demo_service import calculate_grade
student = Student(
    student_id=101,
    name="Ravi",
    marks=85,
    grade=calculate_grade(85),
    
)
student2=Student(
    student_id=102,
    name="Rani",
    marks=75,
    grade=calculate_grade(75))

response = StudentResponse.model_validate(student)
response2 = StudentResponse.model_validate(student2)
print(response)
print(response.model_dump())
print(response2)
print(response2.model_dump())