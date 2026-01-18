class Course:
    def __init__(self, course_name):
        self.course_name = course_name


class Student:
    def __init__(self, name, roll, password):
        self.name = name
        self.roll = roll
        self.enrolled_courses = []
        self.__password = password

    def enroll_course(self, course):
        self.enrolled_courses.append(course.course_name)
        self.save_to_file(course.course_name)

    def save_to_file(self, course_name):
        with open("students.txt", "a", encoding="utf-8") as file:
            file.write(f"Name: {self.name}, Roll: {self.roll}, Course: {course_name}\n")

    def get_password(self):
        return self.__password


def show_all_students():
    try:
        with open("students.txt", "r", encoding="utf-8") as file:
            print("\n All Enrolled Students")
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("No student data found yet.")



course1 = Course("Mathematics")
course2 = Course("Computer Science")

student1 = Student("Md Ahad Ali", 1, "@@Ahad@018")
student1.enroll_course(course1)
student1.enroll_course(course2)

student2 = Student("Md Samad Ali", 2, "@@Samad@@018")
student2.enroll_course(course1)

show_all_students()


print("\nPassword (using getter):", student1.get_password())
