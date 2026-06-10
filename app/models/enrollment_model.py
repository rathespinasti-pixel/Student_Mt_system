from app.extensions import db


class Enrollment(db.Model):  # Fixed: class name was Student instead of Enrollment
    __tablename__ = "enrollments"  # Fixed: table name was "students"

    enrollment_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    student_id = db.Column(db.Integer, nullable=False)
    course_id = db.Column(db.Integer, nullable=False)
    enrollment_date = db.Column(db.String(20), nullable=False)  # Fixed: type should be String, not Integer
    status = db.Column(db.String(20), nullable=False)  # Fixed: db.Column (not db.column)

    def to_dict(self):
        return {
            "enrollment_id": self.enrollment_id,
            "student_id": self.student_id,
            "course_id": self.course_id,
            "enrollment_date": self.enrollment_date,
            "status": self.status,
        }
