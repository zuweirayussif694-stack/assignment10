from datetime import date

class Student:
    def __init__(self, student_id, name, dob):
        self.student_id = student_id
        self.name = name
        self.dob = dob
        self.courses = []
        self.attendance = {}
        self.fees_paid = 0

    def enroll(self, course):
        if course not in self.courses:
            self.courses.append(course)
            course.add_student(self)
            self.attendance[course.course_code] = []
            print(f"{self.name} enrolled in {course.name}.")
        else:
            print(f"{self.name} is already enrolled in {course.name}.")

    def mark_attendance(self, course_code, present=True):
        if course_code in self.attendance:
            self.attendance[course_code].append((date.today(), present))
            print(f"Attendance marked for {self.name} in {course_code}: {'Present' if present else 'Absent'}")
        else:
            print(f"Student not enrolled in course {course_code}.")

    def pay_fee(self, amount):
        self.fees_paid += amount
        print(f"{self.name} paid fees: {amount}. Total paid: {self.fees_paid}")

    def get_profile(self):
        return {
            "Student ID": self.student_id,
            "Name": self.name,
            "DOB": self.dob,
            "Courses": [course.name for course in self.courses],
            "Fees Paid": self.fees_paid
        }

class Course:
    def __init__(self, course_code, name, fee):
        self.course_code = course_code
        self.name = name
        self.fee = fee
        self.students = []

    def add_student(self, student):
        if student not in self.students:
            self.students.append(student)

    def get_attendance(self):
        attendance_record = {}
        for student in self.students:
            attendance_record[student.name] = student.attendance.get(self.course_code, [])
        return attendance_record

class School:
    def __init__(self, name):
        self.name = name
        self.students = {}
        self.courses = {}

    def register_student(self, student_id, name, dob):
        if student_id not in self.students:
            student = Student(student_id, name, dob)
            self.students[student_id] = student
            print(f"Registered student: {name}")
            return student
        else:
            print(f"Student ID {student_id} already exists.")
            return None

    def add_course(self, course_code, name, fee):
        if course_code not in self.courses:
            course = Course(course_code, name, fee)
            self.courses[course_code] = course
            print(f"Added course: {name}")
            return course
        else:
            print(f"Course code {course_code} already exists.")
            return None

    def enroll_student_in_course(self, student_id, course_code):
        student = self.students.get(student_id)
        course = self.courses.get(course_code)
        if student and course:
            student.enroll(course)
        else:
            print("Student or course not found.")

    def mark_attendance(self, student_id, course_code, present=True):
        student = self.students.get(student_id)
        if student:
            student.mark_attendance(course_code, present)
        else:
            print("Student not found.")

    def pay_fee(self, student_id, amount):
        student = self.students.get(student_id)
        if student:
            student.pay_fee(amount)
        else:
            print("Student not found.")

    def get_student_profile(self, student_id):
        student = self.students.get(student_id)
        if student:
            return student.get_profile()
        else:
            print("Student not found.")
            return None

    def get_course_attendance(self, course_code):
        course = self.courses.get(course_code)
        if course:
            return course.get_attendance()
        else:
            print("Course not found.")
            return None



def main():
    school = School("Copilot Academy")
    while True:
        print("\n--- School Management System ---")
        print("1. Register Student")
        print("2. Add Course")
        print("3. Enroll Student in Course")
        print("4. Mark Attendance")
        print("5. Pay Fee")
        print("6. View Student Profile")
        print("7. View Course Attendance")
        print("0. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            student_id = input("Student ID: ")
            name = input("Name: ")
            dob = input("DOB (YYYY-MM-DD): ")
            school.register_student(student_id, name, dob)
        elif choice == "2":
            course_code = input("Course Code: ")
            name = input("Course Name: ")
            fee = float(input("Course Fee: "))
            school.add_course(course_code, name, fee)
        elif choice == "3":
            student_id = input("Student ID: ")
            course_code = input("Course Code: ")
            school.enroll_student_in_course(student_id, course_code)
        elif choice == "4":
            student_id = input("Student ID: ")
            course_code = input("Course Code: ")
            present = input("Present? (yes/no): ").lower() == "yes"
            school.mark_attendance(student_id, course_code, present)
        elif choice == "5":
            student_id = input("Student ID: ")
            amount = float(input("Amount: "))
            school.pay_fee(student_id, amount)
        elif choice == "6":
            student_id = input("Student ID: ")
            profile = school.get_student_profile(student_id)
            if profile:
                for k, v in profile.items():
                    print(f"{k}: {v}")
        elif choice == "7":
            course_code = input("Course Code: ")
            attendance = school.get_course_attendance(course_code)
            if attendance:
                for student, records in attendance.items():
                    print(f"{student}:")
                    for rec in records:
                        print(f"  Date: {rec[0]}, Status: {'Present' if rec[1] else 'Absent'}")
        elif choice == "0":
            print("Exiting system.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()