# SCHOOL MANAGEMENT SYSTEM 

class Person:
    def __init__(self, id, name, gender, contact):
        self.id = id
        self.name = name
        self.gender = gender
        self.contact = contact

class Student(Person):
    def __init__(self, id, name, gender, dob, contact, guardian_name, guardian_contact, course, class_name):
        super().__init__(id, name, gender, contact)
        self.dob = dob
        self.guardian_name = guardian_name
        self.guardian_contact = guardian_contact
        self.course = course
        self.class_name = class_name
        self.is_expelled = False
        self.fees_paid = 0
        self.total_fees = 1000

    def pay_fees(self, amount):
        if self.is_expelled:
            return " Expelled students can't pay fees."
        self.fees_paid += amount
        return f"Paid ${amount}. Total paid: ${self.fees_paid}"

    def __str__(self):
        status = " Expelled" if self.is_expelled else " Active"
        return f"Student {self.id}: {self.name} | {self.course} | {status} | Fees: ${self.fees_paid}/${self.total_fees}"

class Teacher(Person):
    def __init__(self, id, name, gender, contact, department):
        super().__init__(id, name, gender, contact)
        self.department = department
        self.is_fired = False

    def __str__(self):
        status = " Fired" if self.is_fired else " Active"
        return f"Teacher {self.id}: {self.name} | {self.department} | {status}"

class School:
    def __init__(self):
        self.students = []
        self.teachers = []
        self.student_id_counter = 1
        self.teacher_id_counter = 1

    def add_student(self, name, gender, dob, contact, guardian_name, guardian_contact, course, class_name):
        s_id = f"S{self.student_id_counter:03d}"
        new_student = Student(s_id, name, gender, dob, contact, guardian_name, guardian_contact, course, class_name)
        self.students.append(new_student)
        self.student_id_counter += 1
        return f" {name} admitted as {s_id}"

    def add_teacher(self, name, gender, contact, department):
        t_id = f"T{self.teacher_id_counter:03d}"
        new_teacher = Teacher(t_id, name, gender, contact, department)
        self.teachers.append(new_teacher)
        self.teacher_id_counter += 1
        return f" {name} hired as {t_id}"

    def expel_student(self, student_id):
        for s in self.students:
            if s.id == student_id:
                s.is_expelled = True
                return f" {s.name} has been expelled."
        return " Student not found."

    def fire_teacher(self, teacher_id):
        for t in self.teachers:
            if t.id == teacher_id:
                t.is_fired = True
                return f" {t.name} has been fired."
        return " Teacher not found."

    def show_students(self):
        if not self.students:
            return "No students yet."
        return "\n".join(str(s) for s in self.students)

    def show_teachers(self):
        if not self.teachers:
            return "No teachers yet."
        return "\n".join(str(t) for t in self.teachers)

# ----- Let's run it! -----
school = School()

# Add sample students
print(school.add_student("Emma Watson", "Female", "2005-04-15", "123-4567", "Mom Watson", "765-4321", "Science", "10A"))
print(school.add_student("Tom Holland", "Male", "2006-06-01", "555-1234", "Dad Holland", "555-5678", "Arts", "9B"))

# Add sample teachers
print(school.add_teacher("Ms. Lena", "Female", "101-2020", "Mathematics"))
print(school.add_teacher("Mr. James", "Male", "303-4040", "History"))

# Show everyone
print("\n" + "="*50)
print("ALL STUDENTS:\n" + school.show_students())
print("\nALL TEACHERS:\n" + school.show_teachers())

# Expel a student and fire a teacher
print("\n" + "="*50)
print(school.expel_student("S001"))
print(school.fire_teacher("T001"))

# Show updated lists
print("\n" + "="*50)
print("AFTER CHANGES:\n")
print("STUDENTS:\n" + school.show_students())
print("\nTEACHERS:\n" + school.show_teachers())

# Try paying fees
print("\n" + "="*50)
emma = school.students[0]  # Emma is expelled
tom = school.students[1]   # Tom is active
print(f"Paying fees for {emma.name}: {emma.pay_fees(200)}")
print(f"Paying fees for {tom.name}: {tom.pay_fees(300)}")

print("\n" + "="*50)
print("FINAL STUDENT DETAILS:\n" + school.show_students())