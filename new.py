class Student_Record:
    def __init__(self,student_name,student_address,student_roll,student_contact):
       self.student_name=student_name
       self.student_address=student_address
       self.student_contact=student_contact
       self.student_roll=student_roll

    def create_student():
        name=input("Enter your name: ")
        address=input("Enter your address: ")
        rollno=int(input("Enter your roll no: "))
        contact=int(input("Enter your contact: "))
        print("student created successfully")
        details=Student_Record(name,address,rollno,contact)
        return details
Student_Record.create_student()



class course_record:
    def __init__(self,course_name,course_code,course_teacher):
        self.course_name=course_name
        self.course_code=course_code
        self.course_teacher=course_teacher

    def create_course():
        name=input("Enter your course_name: ")
        code=int(input("Enter your course_code: "))
        teacher=(input("Enter your course_teacher: "))
        print("course created successfully")
        details=course_record(name,code,teacher)
        return details
course_record.create_course()



class enrollment_record:
    def __init__(self,course_name,semester_code):
        self.course_name=course_name
        self.semester_code=semester_code

    def create_enrollment():
        semester_code=int(input("Enter your semester_code: "))
        course_name=input("Enter your name: ")
        print("enrollment created successfully")
        details=enrollment_record(course_name,semester_code)
        return details
enrollment_record.create_enrollment()

class teacher_record:
    def __init__(self,teacher_name,teacher_id,teacher_subject, teacher_address):
        self.teacher_name=teacher_name
        self.teacher_id=teacher_id
        self.teacher_subject=teacher_subject
        self.teacher_address=teacher_address

    def create_teacher():
        teacher_name=input("Enter your teacher_name: ")
        teacher_id=int(input("Enter your teacher_id: "))
        teacher_subject=input("Enter your teacher_subject: ")
        teacher_address=input("Enter your teacher_address: ")
        print("teacher created successfully")
        details=teacher_record(teacher_name,teacher_id,teacher_subject,teacher_address)
        return details

teacher_record.create_teacher()


class grade_record:
    def __init__(self,grade,student_id):
        self.grade=grade
        self.student_id=student_id


    def create_grade():
        student_id=int(input("Enter your id: "))
        grade=input("Enter your grade: ")
        print("grade created sucessfully")
        details=grade_record(grade,student_id)
        return details

grade_record.create_grade()




