class Student:
#Represents a student with grades"""
# Class variable
    total_students = 0
    def __init__(self, name, student_id):
        """Initialize student"""
        self.name = name
        self.student_id = student_id
        self.grades = {}
        Student.total_students += 1
    def add_grade(self, subject, grade):
        """Add a grade for a subject"""
        if 0 <= grade <= 100:
            self.grades[subject] = grade
            return True
        return False
    def get_average(self):
        """Calculate average grade"""
        if not self.grades:
            return 0
        return sum(self.grades.values()) / len(self.grades)
    def get_letter_grade(self):
        """Get letter grade based on average"""
        avg = self.get_average()
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        else:
            return 'F'
    def __str__(self):
        """String representation"""
        avg = self.get_average()
        return f"Student: {self.name} (ID: {self.student_id}) - Average: {avg:.2f}"
    @classmethod
    def get_total_students(cls):
        """Get total number of students"""
        return cls.total_students
# Using the Student class
student1 = Student("Alice", "S001")
student1.add_grade("Math", 95)
student1.add_grade("Science", 88)
student1.add_grade("English", 92)
student2 = Student("Bob", "S002")
student2.add_grade("Math", 78)
student2.add_grade("Science", 85)
print(student1)
print(f"Letter Grade: {student1.get_letter_grade()}")
print(f"Total Students: {Student.get_total_students()}")