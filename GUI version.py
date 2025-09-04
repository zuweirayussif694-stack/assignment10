import sys
import datetime
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem,
                             QComboBox, QDateEdit, QTabWidget, QMessageBox, QGroupBox,
                             QFormLayout, QTextEdit, QHeaderView, QSpinBox, QDoubleSpinBox)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont, QIcon, QPalette, QColor
from typing import Dict, List, Optional

class Person:
    """Base class for all people in the school system"""
    def __init__(self, name: str, email: str, phone: str):
        self.name = name
        self.email = email
        self.phone = phone
        self.id = id(self)  # Simple ID generation

    def get_profile(self) -> Dict:
        """Return profile information as a dictionary"""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone
        }

class Student(Person):
    """Student class inheriting from Person"""
    def __init__(self, name: str, email: str, phone: str, grade_level: int):
        super().__init__(name, email, phone)
        self.grade_level = grade_level
        self.enrolled_courses = []  # List of Course objects
        self.attendance = {}  # Dictionary with date as key and status as value
        self.fee_balance = 0.0
        self.fee_payments = []  # List of payment records

    def enroll_in_course(self, course) -> bool:
        """Enroll student in a course if not already enrolled"""
        if course not in self.enrolled_courses:
            self.enrolled_courses.append(course)
            course.add_student(self)
            return True
        return False

    def record_attendance(self, date: datetime.date, status: str) -> None:
        """Record attendance for a specific date"""
        self.attendance[date] = status

    def get_attendance_report(self) -> Dict:
        """Generate attendance report"""
        total_days = len(self.attendance)
        present_days = sum(1 for status in self.attendance.values() if status.lower() == "present")
        
        if total_days == 0:
            attendance_percentage = 0
        else:
            attendance_percentage = (present_days / total_days) * 100
            
        return {
            "total_days": total_days,
            "present_days": present_days,
            "attendance_percentage": attendance_percentage,
            "records": self.attendance
        }

    def make_fee_payment(self, amount: float, description: str = "Fee payment") -> None:
        """Record a fee payment"""
        if amount <= 0:
            raise ValueError("Payment amount must be positive")
            
        self.fee_balance -= amount
        payment_record = {
            "date": datetime.date.today(),
            "amount": amount,
            "description": description
        }
        self.fee_payments.append(payment_record)

    def add_fee_charge(self, amount: float, description: str = "Fee charge") -> None:
        """Add a fee charge to the student's account"""
        if amount <= 0:
            raise ValueError("Charge amount must be positive")
            
        self.fee_balance += amount
        charge_record = {
            "date": datetime.date.today(),
            "amount": amount,
            "description": description
        }
        self.fee_payments.append(charge_record)

    def get_fee_statement(self) -> Dict:
        """Generate fee statement"""
        return {
            "balance": self.fee_balance,
            "payment_history": self.fee_payments
        }

    def get_profile(self) -> Dict:
        """Return student profile information with additional details"""
        profile = super().get_profile()
        profile.update({
            "grade_level": self.grade_level,
            "enrolled_courses": [course.name for course in self.enrolled_courses],
            "fee_balance": self.fee_balance
        })
        return profile

class Course:
    """Course class representing a school course"""
    def __init__(self, name: str, code: str, capacity: int = 30):
        self.name = name
        self.code = code
        self.capacity = capacity
        self.enrolled_students = []  # List of Student objects

    def add_student(self, student: Student) -> bool:
        """Add a student to the course if there's capacity"""
        if len(self.enrolled_students) < self.capacity and student not in self.enrolled_students:
            self.enrolled_students.append(student)
            return True
        return False

    def get_enrollment_count(self) -> int:
        """Get current number of enrolled students"""
        return len(self.enrolled_students)

    def get_course_info(self) -> Dict:
        """Return course information"""
        return {
            "name": self.name,
            "code": self.code,
            "capacity": self.capacity,
            "enrollment_count": self.get_enrollment_count(),
            "available_slots": self.capacity - self.get_enrollment_count()
        }

class SchoolSystem:
    """Main school management system class"""
    def __init__(self):
        self.students = {}  # Dictionary with student ID as key
        self.courses = {}   # Dictionary with course code as key

    def register_student(self, name: str, email: str, phone: str, grade_level: int) -> Student:
        """Register a new student"""
        student = Student(name, email, phone, grade_level)
        self.students[student.id] = student
        return student

    def add_course(self, name: str, code: str, capacity: int = 30) -> Course:
        """Add a new course to the system"""
        course = Course(name, code, capacity)
        self.courses[code] = course
        return course

    def get_student(self, student_id: int) -> Optional[Student]:
        """Get a student by ID"""
        return self.students.get(student_id)

    def get_course(self, course_code: str) -> Optional[Course]:
        """Get a course by code"""
        return self.courses.get(course_code)

    def enroll_student_in_course(self, student_id: int, course_code: str) -> bool:
        """Enroll a student in a course"""
        student = self.get_student(student_id)
        course = self.get_course(course_code)
        
        if student and course:
            return student.enroll_in_course(course)
        return False

    def record_attendance(self, student_id: int, date: datetime.date, status: str) -> bool:
        """Record attendance for a student"""
        student = self.get_student(student_id)
        if student:
            student.record_attendance(date, status)
            return True
        return False

    def process_fee_payment(self, student_id: int, amount: float, description: str = "Fee payment") -> bool:
        """Process a fee payment for a student"""
        student = self.get_student(student_id)
        if student:
            student.make_fee_payment(amount, description)
            return True
        return False

    def add_fee_charge(self, student_id: int, amount: float, description: str = "Fee charge") -> bool:
        """Add a fee charge to a student's account"""
        student = self.get_student(student_id)
        if student:
            student.add_fee_charge(amount, description)
            return True
        return False

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.school = SchoolSystem()
        self.initUI()
        self.create_sample_data()
        
    def initUI(self):
        self.setWindowTitle('School Management System')
        self.setGeometry(100, 100, 1000, 700)
        
        # Set application style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QTabWidget::pane {
                border: 1px solid #cccccc;
                background: white;
            }
            QTabBar::tab {
                background: #e0e0e0;
                padding: 8px;
                border: 1px solid #cccccc;
                border-bottom: none;
                border-top-left-radius: 4px;
                border-top-right-radius: 4px;
            }
            QTabBar::tab:selected {
                background: white;
                margin-bottom: -1px;
            }
            QGroupBox {
                font-weight: bold;
                border: 1px solid #cccccc;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top center;
                padding: 0 5px;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton#danger {
                background-color: #f44336;
            }
            QPushButton#danger:hover {
                background-color: #d32f2f;
            }
            QTableWidget {
                gridline-color: #ddd;
                border: 1px solid #ddd;
            }
            QTableWidget::item:selected {
                background-color: #e3f2fd;
            }
            QHeaderView::section {
                background-color: #f0f0f0;
                padding: 8px;
                border: 1px solid #ddd;
                font-weight: bold;
            }
        """)
        
        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        # Create title label
        title = QLabel("School Management System")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 24px; font-weight: bold; margin: 15px; color: #333;")
        layout.addWidget(title)
        
        # Create tab widget
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)
        
        # Create tabs
        self.create_registration_tab()
        self.create_enrollment_tab()
        self.create_attendance_tab()
        self.create_fees_tab()
        self.create_profile_tab()
        
    def create_sample_data(self):
        # Add some sample courses
        self.school.add_course("Mathematics", "MATH101", 25)
        self.school.add_course("Science", "SCI101", 20)
        self.school.add_course("English", "ENG101", 30)
        self.school.add_course("History", "HIST101", 25)
        self.school.add_course("Computer Science", "CS101", 15)
        
        # Refresh course lists
        self.update_course_combos()
        
    def create_registration_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Registration form group
        form_group = QGroupBox("Student Registration")
        form_layout = QFormLayout()
        
        self.name_input = QLineEdit()
        self.email_input = QLineEdit()
        self.phone_input = QLineEdit()
        self.grade_input = QSpinBox()
        self.grade_input.setRange(1, 12)
        self.grade_input.setValue(9)
        
        form_layout.addRow("Name:", self.name_input)
        form_layout.addRow("Email:", self.email_input)
        form_layout.addRow("Phone:", self.phone_input)
        form_layout.addRow("Grade Level:", self.grade_input)
        
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Register button
        register_btn = QPushButton("Register Student")
        register_btn.clicked.connect(self.register_student)
        layout.addWidget(register_btn)
        
        # Students table
        table_group = QGroupBox("Registered Students")
        table_layout = QVBoxLayout()
        
        self.students_table = QTableWidget()
        self.students_table.setColumnCount(5)
        self.students_table.setHorizontalHeaderLabels(["ID", "Name", "Email", "Phone", "Grade"])
        self.students_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        table_layout.addWidget(self.students_table)
        table_group.setLayout(table_layout)
        layout.addWidget(table_group)
        
        self.tabs.addTab(tab, "Registration")
        
    def create_enrollment_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Enrollment form group
        form_group = QGroupBox("Course Enrollment")
        form_layout = QFormLayout()
        
        self.enroll_student_id = QLineEdit()
        self.enroll_course_code = QComboBox()
        
        form_layout.addRow("Student ID:", self.enroll_student_id)
        form_layout.addRow("Course Code:", self.enroll_course_code)
        
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Enroll button
        enroll_btn = QPushButton("Enroll Student")
        enroll_btn.clicked.connect(self.enroll_student)
        layout.addWidget(enroll_btn)
        
        # Courses table
        table_group = QGroupBox("Available Courses")
        table_layout = QVBoxLayout()
        
        self.courses_table = QTableWidget()
        self.courses_table.setColumnCount(5)
        self.courses_table.setHorizontalHeaderLabels(["Code", "Name", "Capacity", "Enrolled", "Available"])
        self.courses_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        table_layout.addWidget(self.courses_table)
        table_group.setLayout(table_layout)
        layout.addWidget(table_group)
        
        self.tabs.addTab(tab, "Enrollment")
        
    def create_attendance_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Attendance form group
        form_group = QGroupBox("Record Attendance")
        form_layout = QFormLayout()
        
        self.attendance_student_id = QLineEdit()
        self.attendance_date = QDateEdit()
        self.attendance_date.setDate(QDate.currentDate())
        self.attendance_date.setCalendarPopup(True)
        self.attendance_status = QComboBox()
        self.attendance_status.addItems(["Present", "Absent", "Late"])
        
        form_layout.addRow("Student ID:", self.attendance_student_id)
        form_layout.addRow("Date:", self.attendance_date)
        form_layout.addRow("Status:", self.attendance_status)
        
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Buttons layout
        buttons_layout = QHBoxLayout()
        
        record_btn = QPushButton("Record Attendance")
        record_btn.clicked.connect(self.record_attendance)
        buttons_layout.addWidget(record_btn)
        
        view_report_btn = QPushButton("View Attendance Report")
        view_report_btn.clicked.connect(self.view_attendance_report)
        buttons_layout.addWidget(view_report_btn)
        
        layout.addLayout(buttons_layout)
        
        # Attendance report area
        report_group = QGroupBox("Attendance Report")
        report_layout = QVBoxLayout()
        
        self.attendance_report = QTextEdit()
        self.attendance_report.setReadOnly(True)
        
        report_layout.addWidget(self.attendance_report)
        report_group.setLayout(report_layout)
        layout.addWidget(report_group)
        
        self.tabs.addTab(tab, "Attendance")
        
    def create_fees_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Fee management form group
        form_group = QGroupBox("Fee Management")
        form_layout = QFormLayout()
        
        self.fee_student_id = QLineEdit()
        self.fee_amount = QDoubleSpinBox()
        self.fee_amount.setRange(0, 10000)
        self.fee_amount.setPrefix("$ ")
        self.fee_description = QLineEdit()
        
        form_layout.addRow("Student ID:", self.fee_student_id)
        form_layout.addRow("Amount:", self.fee_amount)
        form_layout.addRow("Description:", self.fee_description)
        
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Buttons layout
        buttons_layout = QHBoxLayout()
        
        check_balance_btn = QPushButton("Check Balance")
        check_balance_btn.clicked.connect(self.check_balance)
        buttons_layout.addWidget(check_balance_btn)
        
        make_payment_btn = QPushButton("Make Payment")
        make_payment_btn.clicked.connect(self.make_payment)
        buttons_layout.addWidget(make_payment_btn)
        
        add_charge_btn = QPushButton("Add Charge")
        add_charge_btn.setObjectName("danger")
        add_charge_btn.clicked.connect(self.add_charge)
        buttons_layout.addWidget(add_charge_btn)
        
        layout.addLayout(buttons_layout)
        
        # Balance display
        self.balance_label = QLabel("Balance: $0.00")
        self.balance_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #333; padding: 10px;")
        self.balance_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.balance_label)
        
        # Fee history
        history_group = QGroupBox("Fee History")
        history_layout = QVBoxLayout()
        
        self.fee_history = QTableWidget()
        self.fee_history.setColumnCount(4)
        self.fee_history.setHorizontalHeaderLabels(["Date", "Type", "Amount", "Description"])
        self.fee_history.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        history_layout.addWidget(self.fee_history)
        history_group.setLayout(history_layout)
        layout.addWidget(history_group)
        
        self.tabs.addTab(tab, "Fees")
        
    def create_profile_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        
        # Profile search form
        form_group = QGroupBox("Student Profile")
        form_layout = QFormLayout()
        
        self.profile_student_id = QLineEdit()
        
        form_layout.addRow("Student ID:", self.profile_student_id)
        
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # View profile button
        view_btn = QPushButton("View Profile")
        view_btn.clicked.connect(self.view_profile)
        layout.addWidget(view_btn)
        
        # Profile display
        profile_display_group = QGroupBox("Profile Details")
        profile_layout = QVBoxLayout()
        
        self.profile_display = QTextEdit()
        self.profile_display.setReadOnly(True)
        
        profile_layout.addWidget(self.profile_display)
        profile_display_group.setLayout(profile_layout)
        layout.addWidget(profile_display_group)
        
        self.tabs.addTab(tab, "Profile")
        
    def update_course_combos(self):
        # Update course combo boxes with available courses
        self.enroll_course_code.clear()
        self.enroll_course_code.addItems(list(self.school.courses.keys()))
        
    def update_students_table(self):
        # Update students table with all registered students
        self.students_table.setRowCount(len(self.school.students))
        
        for row, student_id in enumerate(self.school.students):
            student = self.school.students[student_id]
            self.students_table.setItem(row, 0, QTableWidgetItem(str(student.id)))
            self.students_table.setItem(row, 1, QTableWidgetItem(student.name))
            self.students_table.setItem(row, 2, QTableWidgetItem(student.email))
            self.students_table.setItem(row, 3, QTableWidgetItem(student.phone))
            self.students_table.setItem(row, 4, QTableWidgetItem(str(student.grade_level)))
    
    def update_courses_table(self):
        # Update courses table with all available courses
        self.courses_table.setRowCount(len(self.school.courses))
        
        for row, course_code in enumerate(self.school.courses):
            course = self.school.courses[course_code]
            info = course.get_course_info()
            self.courses_table.setItem(row, 0, QTableWidgetItem(course.code))
            self.courses_table.setItem(row, 1, QTableWidgetItem(course.name))
            self.courses_table.setItem(row, 2, QTableWidgetItem(str(info["capacity"])))
            self.courses_table.setItem(row, 3, QTableWidgetItem(str(info["enrollment_count"])))
            self.courses_table.setItem(row, 4, QTableWidgetItem(str(info["available_slots"])))
    
    def register_student(self):
        name = self.name_input.text().strip()
        email = self.email_input.text().strip()
        phone = self.phone_input.text().strip()
        grade_level = self.grade_input.value()
        
        if not all([name, email, phone]):
            QMessageBox.warning(self, "Error", "All fields are required!")
            return
            
        try:
            student = self.school.register_student(name, email, phone, grade_level)
            self.school.add_fee_charge(student.id, 500.00, "Registration fee")
            
            # Clear form
            self.name_input.clear()
            self.email_input.clear()
            self.phone_input.clear()
            self.grade_input.setValue(9)
            
            # Update tables
            self.update_students_table()
            
            QMessageBox.information(self, "Success", f"Student registered successfully! ID: {student.id}")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Registration failed: {str(e)}")
    
    def enroll_student(self):
        student_id = self.enroll_student_id.text().strip()
        course_code = self.enroll_course_code.currentText()
        
        if not student_id:
            QMessageBox.warning(self, "Error", "Student ID is required!")
            return
            
        try:
            student_id = int(student_id)
            if self.school.enroll_student_in_course(student_id, course_code):
                self.update_courses_table()
                QMessageBox.information(self, "Success", "Student enrolled successfully!")
            else:
                QMessageBox.warning(self, "Error", "Enrollment failed. Check if student ID is valid or if course is full.")
                
        except ValueError:
            QMessageBox.warning(self, "Error", "Student ID must be a number!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Enrollment failed: {str(e)}")
    
    def record_attendance(self):
        student_id = self.attendance_student_id.text().strip()
        date = self.attendance_date.date().toPyDate()
        status = self.attendance_status.currentText()
        
        if not student_id:
            QMessageBox.warning(self, "Error", "Student ID is required!")
            return
            
        try:
            student_id = int(student_id)
            if self.school.record_attendance(student_id, date, status):
                QMessageBox.information(self, "Success", "Attendance recorded successfully!")
            else:
                QMessageBox.warning(self, "Error", "Failed to record attendance. Check if student ID is valid.")
                
        except ValueError:
            QMessageBox.warning(self, "Error", "Student ID must be a number!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Attendance recording failed: {str(e)}")
    
    def view_attendance_report(self):
        student_id = self.attendance_student_id.text().strip()
        
        if not student_id:
            QMessageBox.warning(self, "Error", "Student ID is required!")
            return
            
        try:
            student_id = int(student_id)
            student = self.school.get_student(student_id)
            
            if student:
                report = student.get_attendance_report()
                
                report_text = f"ATTENDANCE REPORT FOR {student.name}\n"
                report_text += "=" * 40 + "\n\n"
                report_text += f"Total Days: {report['total_days']}\n"
                report_text += f"Present Days: {report['present_days']}\n"
                report_text += f"Attendance Percentage: {report['attendance_percentage']:.1f}%\n\n"
                report_text += "DETAILED RECORDS:\n"
                report_text += "-" * 20 + "\n"
                
                for date, status in report['records'].items():
                    report_text += f"{date}: {status}\n"
                    
                self.attendance_report.setPlainText(report_text)
            else:
                QMessageBox.warning(self, "Error", "Student not found!")
                
        except ValueError:
            QMessageBox.warning(self, "Error", "Student ID must be a number!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to generate report: {str(e)}")
    
    def check_balance(self):
        student_id = self.fee_student_id.text().strip()
        
        if not student_id:
            QMessageBox.warning(self, "Error", "Student ID is required!")
            return
            
        try:
            student_id = int(student_id)
            student = self.school.get_student(student_id)
            
            if student:
                self.balance_label.setText(f"Balance: ${student.fee_balance:.2f}")
                self.show_fee_history(student)
            else:
                QMessageBox.warning(self, "Error", "Student not found!")
                
        except ValueError:
            QMessageBox.warning(self, "Error", "Student ID must be a number!")
    
    def show_fee_history(self, student):
        self.fee_history.setRowCount(0)
        
        statement = student.get_fee_statement()
        
        for payment in statement['payment_history']:
            row = self.fee_history.rowCount()
            self.fee_history.insertRow(row)
            
            amount = payment['amount']
            description = payment['description']
            date = payment['date']
            transaction_type = "Payment" if amount < 0 else "Charge"
            
            self.fee_history.setItem(row, 0, QTableWidgetItem(str(date)))
            self.fee_history.setItem(row, 1, QTableWidgetItem(transaction_type))
            self.fee_history.setItem(row, 2, QTableWidgetItem(f"${abs(amount):.2f}"))
            self.fee_history.setItem(row, 3, QTableWidgetItem(description))
    
    def make_payment(self):
        student_id = self.fee_student_id.text().strip()
        amount = self.fee_amount.value()
        description = self.fee_description.text().strip() or "Fee payment"
        
        if not student_id:
            QMessageBox.warning(self, "Error", "Student ID is required!")
            return
            
        try:
            student_id = int(student_id)
            
            if self.school.process_fee_payment(student_id, amount, description):
                self.check_balance()  # Refresh balance and history
                self.fee_amount.setValue(0)
                self.fee_description.clear()
                QMessageBox.information(self, "Success", "Payment processed successfully!")
            else:
                QMessageBox.warning(self, "Error", "Payment failed. Check if student ID is valid.")
                
        except ValueError:
            QMessageBox.warning(self, "Error", "Student ID must be a number!")
    
    def add_charge(self):
        student_id = self.fee_student_id.text().strip()
        amount = self.fee_amount.value()
        description = self.fee_description.text().strip() or "Fee charge"
        
        if not student_id:
            QMessageBox.warning(self, "Error", "Student ID is required!")
            return
            
        try:
            student_id = int(student_id)
            
            if self.school.add_fee_charge(student_id, amount, description):
                self.check_balance()  # Refresh balance and history
                self.fee_amount.setValue(0)
                self.fee_description.clear()
                QMessageBox.information(self, "Success", "Charge added successfully!")
            else:
                QMessageBox.warning(self, "Error", "Charge failed. Check if student ID is valid.")
                
        except ValueError:
            QMessageBox.warning(self, "Error", "Student ID must be a number!")
    
    def view_profile(self):
        student_id = self.profile_student_id.text().strip()
        
        if not student_id:
            QMessageBox.warning(self, "Error", "Student ID is required!")
            return
            
        try:
            student_id = int(student_id)
            student = self.school.get_student(student_id)
            
            if student:
                profile = student.get_profile()
                attendance = student.get_attendance_report()
                
                profile_text = f"PROFILE FOR: {profile['name']}\n"
                profile_text += "=" * 40 + "\n\n"
                profile_text += f"ID: {profile['id']}\n"
                profile_text += f"Email: {profile['email']}\n"
                profile_text += f"Phone: {profile['phone']}\n"
                profile_text += f"Grade Level: {profile['grade_level']}\n"
                profile_text += f"Fee Balance: ${profile['fee_balance']:.2f}\n\n"
                profile_text += f"Enrolled Courses: {', '.join(profile['enrolled_courses']) or 'None'}\n\n"
                profile_text += f"ATTENDANCE SUMMARY:\n"
                profile_text += f"Total Days: {attendance['total_days']}\n"
                profile_text += f"Present Days: {attendance['present_days']}\n"
                profile_text += f"Attendance Percentage: {attendance['attendance_percentage']:.1f}%\n\n"
                
                # Display fee history
                statement = student.get_fee_statement()
                profile_text += "FEE PAYMENT HISTORY:\n"
                profile_text += "-" * 20 + "\n"
                
                for payment in statement['payment_history']:
                    amount = payment['amount']
                    description = payment['description']
                    date = payment['date']
                    transaction_type = "Payment" if amount < 0 else "Charge"
                    profile_text += f"{date}: {transaction_type} of ${abs(amount):.2f} - {description}\n"
                
                self.profile_display.setPlainText(profile_text)
            else:
                QMessageBox.warning(self, "Error", "Student not found!")
                
        except ValueError:
            QMessageBox.warning(self, "Error", "Student ID must be a number!")
    
    def showEvent(self, event):
        # Update tables when the window is shown
        self.update_students_table()
        self.update_courses_table()
        super().showEvent(event)

def main():
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()