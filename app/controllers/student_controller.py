from flask import jsonify, request

from app.extensions import db
from app.models.student_model import Student


def _validate_student_payload(data, student_id=None):
    errors = []
    if not data:
        return ["Request body is required."]

    email = data.get("email")
    if email is None or str(email).strip() == "":
        errors.append("email is required.")
    elif str(email).strip():
        q = Student.query.filter(Student.email == str(email).strip())
        if student_id:
            q = q.filter(Student.id != student_id)
        if q.first():
            errors.append("student email already exists.")

    first_name = data.get("first_name")
    if first_name is None:
        errors.append("first_name is required.")

    last_name = data.get("last_name")
    if last_name is None:
        errors.append("last_name is required.")

    dob = data.get("date_of_birth")
    if dob is None or str(dob).strip() == "":
        errors.append("date_of_birth is required.")  # Fixed: typo "required0" -> "required."

    return errors


def create_student():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body is required."}), 400

    errors = _validate_student_payload(data)
    if errors:
        return jsonify({"errors": errors}), 400

    try:
        student = Student(
            first_name=data.get("first_name").strip(),
            last_name=data.get("last_name").strip(),
            email=data.get("email").strip(),  # Fixed: was data.get("duration_months")
            date_of_birth=data.get("date_of_birth"),
        )
        db.session.add(student)
        db.session.commit()
        return jsonify({"message": "student created successfully.", "student": student.to_dict()}), 201
    except Exception:
        db.session.rollback()
        return jsonify({"error": "An internal server error occurred."}), 500


def get_students():
    students = Student.query.all()
    return jsonify({"students": [s.to_dict() for s in students]}), 200


def get_student(student_id):
    student = Student.query.get(student_id)
    if not student:
        return jsonify({"error": "student not found."}), 404
    return jsonify({"student": student.to_dict()}), 200


def update_student(student_id):
    student = Student.query.get(student_id)
    if not student:
        return jsonify({"error": "student not found."}), 404

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "No data provided to update."}), 400

    errors = _validate_student_payload(data, student_id=student_id)
    if errors:
        return jsonify({"errors": errors}), 400

    try:
        student.first_name = data.get("first_name").strip()
        student.last_name = data.get("last_name")
        student.email = data.get("email")
        student.date_of_birth = data.get("date_of_birth")
        db.session.commit()
        return jsonify({"message": "student updated successfully.", "student": student.to_dict()}), 200
    except Exception:
        db.session.rollback()
        return jsonify({"error": "An internal server error occurred."}), 500


def delete_student(student_id):
    student = Student.query.get(student_id)
    if not student:
        return jsonify({"error": "student not found."}), 404
    try:
        db.session.delete(student)
        db.session.commit()
        return jsonify({"message": "student deleted successfully."}), 200
    except Exception:
        db.session.rollback()
        return jsonify({"error": "An internal server error occurred."}), 500
