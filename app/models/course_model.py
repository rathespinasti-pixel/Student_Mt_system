from app.extensions import db


class Course(db.Model):  # Fixed: class name was Student instead of Course
    __tablename__ = "courses"  # Fixed: table name was "students"

    course_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    course_code = db.Column(db.String(20), nullable=False)
    course_name = db.Column(db.String(100), nullable=False)
    credits = db.Column(db.Integer, nullable=False)  # Fixed: missing type, removed unique=True
    lecturer_id = db.Column(db.Integer, nullable=False)  # Fixed: db.Column (not db.column)

    def to_dict(self):
        return {
            "course_id": self.course_id,
            "course_code": self.course_code,
            "course_name": self.course_name,
            "credits": self.credits,
            "lecturer_id": self.lecturer_id,
        }
