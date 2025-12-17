import json
import os

# JSON file path for persistent storage
JSON_FILE_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "students.json")


def _read_students_from_file():
    """Read students from JSON file."""
    try:
        if os.path.exists(JSON_FILE_PATH):
            with open(JSON_FILE_PATH, 'r') as f:
                return json.load(f)
        return []
    except Exception as e:
        print(f"Error reading students file: {str(e)}")
        return []


def _write_students_to_file(students_data):
    """Write students to JSON file."""
    try:
        with open(JSON_FILE_PATH, 'w') as f:
            json.dump(students_data, f, indent=2)
    except Exception as e:
        print(f"Error writing students file: {str(e)}")
        raise Exception(f"Error saving data: {str(e)}")


def get_all_students():
    try:
        return _read_students_from_file()
    except Exception as e:
        raise Exception(f"Error getting students: {str(e)}")


def get_student_by_id(student_id):
    try:
        students_data = _read_students_from_file()
        for student in students_data:
            if student["student_id"] == student_id:
                return student
        return None
    except Exception as e:
        raise Exception(f"Error getting student: {str(e)}")


def create_student(student):
    try:
        students_data = _read_students_from_file()
        students_data.append(student)
        _write_students_to_file(students_data)
        return student
    except Exception as e:
        raise Exception(f"Error creating student: {str(e)}")


def update_student_full(student_id, student):
    try:
        students_data = _read_students_from_file()
        for i, s in enumerate(students_data):
            if s["student_id"] == student_id:
                students_data[i] = student
                _write_students_to_file(students_data)
                return student
        return None
    except Exception as e:
        raise Exception(f"Error updating student: {str(e)}")


def update_student_partial(student_id, student_data):
    try:
        students_data = _read_students_from_file()
        for i, s in enumerate(students_data):
            if s["student_id"] == student_id:
                for key, value in student_data.items():
                    if value is not None:
                        students_data[i][key] = value
                _write_students_to_file(students_data)
                return students_data[i]
        return None
    except Exception as e:
        raise Exception(f"Error updating student: {str(e)}")


def delete_student(student_id):
    try:
        students_data = _read_students_from_file()
        for i, s in enumerate(students_data):
            if s["student_id"] == student_id:
                deleted_student = students_data.pop(i)
                _write_students_to_file(students_data)
                return deleted_student
        return None
    except Exception as e:
        raise Exception(f"Error deleting student: {str(e)}")


def create_students_bulk(students_list):
    """Create multiple students at once."""
    try:
        students_data = _read_students_from_file()
        existing_ids = {s["student_id"] for s in students_data}
        
        added_students = []
        skipped_students = []
        
        for student in students_list:
            if student["student_id"] in existing_ids:
                skipped_students.append({
                    "student_id": student["student_id"],
                    "reason": "Student ID already exists"
                })
            else:
                students_data.append(student)
                existing_ids.add(student["student_id"])
                added_students.append(student)
        
        if added_students:
            _write_students_to_file(students_data)
        
        return {
            "added": added_students,
            "skipped": skipped_students,
            "added_count": len(added_students),
            "skipped_count": len(skipped_students)
        }
    except Exception as e:
        raise Exception(f"Error creating students in bulk: {str(e)}")
