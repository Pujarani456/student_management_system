from fastapi import APIRouter, HTTPException, status
from fastapi.responses import JSONResponse
from app.schemas.student_schemas import StudentSchema, StudentUpdateSchema, BulkStudentSchema
from app.repositories import student_repository

router = APIRouter(prefix="/students", tags=["Students"])


# CREATE - Add new student
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_student(student: StudentSchema):
    try:
        existing_student = student_repository.get_student_by_id(student.student_id)
        if existing_student:
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={"message": "Student with this ID already exists", "success": False}
            )
        
        new_student = student_repository.create_student(student.dict())
        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content={"message": "Student created successfully", "success": True, "data": new_student}
        )
    except Exception as e:
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"message": f"Error creating student: {str(e)}", "success": False}
        )


# CREATE BULK - Add multiple students
@router.post("/bulk", status_code=status.HTTP_201_CREATED)
def create_students_bulk(bulk_data: BulkStudentSchema):
    try:
        if not bulk_data.students:
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={"message": "No students provided", "success": False}
            )
        
        students_list = [student.dict() for student in bulk_data.students]
        result = student_repository.create_students_bulk(students_list)
        
        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content={
                "message": f"Bulk create completed: {result['added_count']} added, {result['skipped_count']} skipped",
                "success": True,
                "data": result
            }
        )
    except Exception as e:
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"message": f"Error creating students in bulk: {str(e)}", "success": False}
        )


# READ - Get all students
@router.get("/", status_code=status.HTTP_200_OK)
def get_all_students():
    try:
        students = student_repository.get_all_students()
        if not students:
            return JSONResponse(
                status_code=status.HTTP_404_NOT_FOUND,
                content={"message": "No students found", "success": False}
            )
        
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"message": "Students retrieved successfully", "success": True, "data": students, "count": len(students)}
        )
    except Exception as e:
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"message": f"Error retrieving students: {str(e)}", "success": False}
        )


# READ - Get single student by ID
@router.get("/{student_id}", status_code=status.HTTP_200_OK)
def get_student(student_id: int):
    try:
        student = student_repository.get_student_by_id(student_id)
        if not student:
            return JSONResponse(
                status_code=status.HTTP_404_NOT_FOUND,
                content={"message": "Student not found", "success": False}
            )
        
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"message": "Student retrieved successfully", "success": True, "data": student}
        )
    except Exception as e:
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"message": f"Error retrieving student: {str(e)}", "success": False}
        )


# UPDATE - Full update with PUT (all fields required)
@router.put("/{student_id}", status_code=status.HTTP_200_OK)
def update_student_put(student_id: int, student: StudentSchema):
    try:
        if student.student_id != student_id:
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={"message": "Student ID in URL and body must match", "success": False}
            )
        
        existing_student = student_repository.get_student_by_id(student_id)
        if not existing_student:
            return JSONResponse(
                status_code=status.HTTP_404_NOT_FOUND,
                content={"message": "Student not found", "success": False}
            )
        
        updated_student = student_repository.update_student_full(student_id, student.dict())
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"message": "Student updated successfully with PUT method", "success": True, "data": updated_student}
        )
    except Exception as e:
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"message": f"Error updating student: {str(e)}", "success": False}
        )


# UPDATE - with PATCH
@router.patch("/{student_id}", status_code=status.HTTP_200_OK)
def update_student_patch(student_id: int, student: StudentUpdateSchema):
    try:
        existing_student = student_repository.get_student_by_id(student_id)
        if not existing_student:
            return JSONResponse(
                status_code=status.HTTP_404_NOT_FOUND,
                content={"message": "Student not found", "success": False}
            )
        
        update_data = student.dict(exclude_unset=True)
        if not update_data:
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={"message": "No fields provided for update", "success": False}
            )
        
        updated_student = student_repository.update_student_partial(student_id, update_data)
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"message": "Student updated successfully with PATCH method", "success": True, "data": updated_student}
        )
    except Exception as e:
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"message": f"Error updating student: {str(e)}", "success": False}
        )


# DELETE - Remove student
@router.delete("/{student_id}", status_code=status.HTTP_200_OK)
def delete_student(student_id: int):
    try:
        deleted_student = student_repository.delete_student(student_id)
        if not deleted_student:
            return JSONResponse(
                status_code=status.HTTP_404_NOT_FOUND,
                content={"message": "Student not found", "success": False}
            )
        
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"message": "Student deleted successfully", "success": True, "data": deleted_student}
        )
    except Exception as e:
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"message": f"Error deleting student: {str(e)}", "success": False}
        )


