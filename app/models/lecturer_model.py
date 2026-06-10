from app.extensions import db


class Lecturer(db.Model):  # Fixed: class name was Student instead of Lecturer
    __tablename__ = "lecturers"  # Fixed: table name was "students"

    lecturer_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    department = db.Column(db.String(100), nullable=False)  # Fixed: db.Column (not db.column)

    def to_dict(self):
        return {
            "lecturer_id": self.lecturer_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email": self.email,
            "department": self.department,
        }
