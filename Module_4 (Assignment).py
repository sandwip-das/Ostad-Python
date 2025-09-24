# Base Class: Person
class Person:
    total_people = 0  # class variable to count objects

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.total_people += 1  # increment count on each object creation

    def introduce(self):
        return f"Hi, I am {self.name}, {self.age} years old."

    @classmethod
    def get_total_people(cls):
        return f"Total people created: {cls.total_people}"


# Derived Class: Student
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
        self.course_list = []
        self.__gpa = 0.0  # private attribute

    def enroll_course(self, course):
        self.course_list.append(course)
        print(f"{self.name} enrolled in {course}")

    def show_courses(self):
        return f"{self.name}'s courses: {', '.join(self.course_list) if self.course_list else 'No courses enrolled'}"

    # GPA getter and setter with validation
    @property
    def gpa(self):
        return self.__gpa

    @gpa.setter
    def gpa(self, value):
        if 0 <= value <= 4.0:
            self.__gpa = value
        else:
            raise ValueError("GPA must be between 0 and 4.0")

    # Static method for ID validation
    @staticmethod
    def is_valid_id(student_id):
        return isinstance(student_id, str) and student_id.startswith("S-")

# Derived Class: Teacher
class Teacher(Person):
    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    def introduce(self):
        return f"I am Professor {self.name}, teaching {self.subject}."


# Polymorphism Example
def display_role(person):
    if isinstance(person, Student):
        return f"{person.name} is a Student."
    elif isinstance(person, Teacher):
        return f"{person.name} is a Teacher."
    else:
        return f"{person.name}'s role is unknown."

# Inheritance Type: GraduateStudent
class GraduateStudent(Student):
    def __init__(self, name, age, student_id, thesis_title):
        super().__init__(name, age, student_id)
        self.thesis_title = thesis_title

    def show_thesis(self):
        return f"Graduate Student {self.name}'s thesis: {self.thesis_title}"


# ---------------- Testing the System ----------------
if __name__ == "__main__":
    # Create objects
    per1 = Person("Alim", 40)
    stu1 = Student("Aabir", 20, "S-101")
    teacher1 = Teacher("Dr. Hasan", 50, "T-500", "Physics")
    g_stu1 = GraduateStudent("Maruf", 25, "S-201", "Quantum Computing in AI")

    # Introductions
    print(per1.introduce())
    print(stu1.introduce())
    print(teacher1.introduce())

    # Enroll courses
    stu1.enroll_course("Math")
    stu1.enroll_course("CS101")
    print(stu1.show_courses())

    # GPA handling
    stu1.gpa = 3.56
    print(f"{stu1.name}'s GPA: {stu1.gpa}")

    # Graduate student thesis
    print(g_stu1.show_thesis())

    # Polymorphism
    print(display_role(stu1))
    print(display_role(teacher1))
    print(display_role(per1))

    # Class method usage
    print(Person.get_total_people())

    # Static method usage
    print(f"Valid ID? {Student.is_valid_id('S-999')}")
    print(f"Valid ID? {Student.is_valid_id('12345')}")
