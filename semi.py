#Semi Final Project

# ==========================================
# GRADING SYSTEM
# ==========================================

GRADES = [
    (90, "A", 4.000),
    (85, "A-", 3.666),
    (80, "B+", 3.333),
    (75, "B", 3.000),
    (70, "B-", 2.666),
    (65, "C+", 2.333),
    (60, "C", 2.000),
    (56, "C-", 1.666),
    (53, "D+", 1.333),
    (50, "D", 1.000),
    (0, "F", 0.000)
]


def get_grade(score):
    for minimum, letter, points in GRADES:
        if score >= minimum:
            return letter, points


# ==========================================
# COURSES
# ==========================================

COURSES = {
    "Linear Algebra": 3,
    "Calculus": 3,
    "Introduction to Computer Systems": 3,
    "Introduction to Data Sciences": 3,
    "Programming I": 3,
    "Critical Thinking": 2,

    "Probability and Statistics I": 3,
    "Discrete Structures": 3,
    "Data Structures and Algorithms": 3,
    "Introduction to Artificial Intelligence": 3,
    "Programming II": 3,
    "Innovation & Entrepreneurship": 2,

    "Probability and Statistics II": 3,
    "Introduction to Databases": 3,
    "Numerical Computations": 3,
    "Advanced Calculus": 3,
    "Data Science Methodology": 3,
    "Cloud Computing": 3,
    "Machine Learning": 3,
    "Data Mining and Analytics": 3,
    "Data Science Tools and Software": 3,
    "Regression Analysis": 3,

    "Stochastic Processes": 3,
    "Design and Analysis of Experiments": 3,
    "Data Visualization Tools": 3,
    "Data Computation and Analysis": 3,
    "Survey Methodology": 3,
    "Computing Intensive Statistical Methods": 3,

    "Big Data Analytics": 3,
    "Introduction to Social Networks": 3,
    "Simulations": 3,
    "Project I": 3,

    "Social Data Analytics": 3,
    "Distributed Data Analysis": 3,
    "Stream Processing": 3,
    "Project II": 3
}


# ==========================================
# FACULTY MEMBER
# ==========================================

class FacultyMember:

    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id

    def display_info(self):
        pass


# ==========================================
# STUDENT
# INHERITANCE
# ==========================================

class Student(FacultyMember):

    def __init__(self, name, student_id, level):

        super().__init__(name, student_id)

        self.__student_id = student_id
        self.__level = level

        # Each student has their own grades
        self.__grades = {}


    # ======================================
    # ENCAPSULATION
    # ======================================

    def get_student_id(self):
        return self.__student_id


    def get_level(self):
        return self.__level


    def add_grade(self, course, score):

        credits = COURSES[course]

        letter, points = get_grade(score)

        self.__grades[course] = {
            "score": score,
            "credits": credits,
            "letter": letter,
            "points": points
        }


    def get_grades(self):
        return self.__grades


    # ======================================
    # GPA
    # ======================================

    def get_gpa(self):

        total_points = 0
        total_credits = 0

        for course in self.__grades:

            points = self.__grades[course]["points"]
            credits = self.__grades[course]["credits"]

            total_points += points * credits
            total_credits += credits

        if total_credits == 0:
            return 0

        return total_points / total_credits


    # ======================================
    # CGPA
    # ======================================

    def get_cgpa(self):

        # In this simple project,
        # all entered courses are used
        # to calculate the overall CGPA.

        return self.get_gpa()


    # ======================================
    # ACADEMIC STANDING
    # ======================================

    def get_standing(self):

        cgpa = self.get_cgpa()

        if cgpa >= 2.000:
            return "Good Standing"

        elif cgpa >= 1.666:
            return "Academic Warning"

        else:
            return "Academic Probation"


    # ======================================
    # POLYMORPHISM
    # ======================================

    def display_info(self):

        print("\n==========================================")
        print("STUDENT TRANSCRIPT")
        print("==========================================")

        print("Name:", self.name)
        print("ID:", self.__student_id)
        print("Level:", self.__level)

        print("\nCourses:")

        for course in self.__grades:

            info = self.__grades[course]

            print(
                course,
                "| Score:", info["score"],
                "| Grade:", info["letter"],
                "| Points:", info["points"],
                "| Credits:", info["credits"]
            )

        print("\nGPA:", round(self.get_gpa(), 3))
        print("CGPA:", round(self.get_cgpa(), 3))
        print("Standing:", self.get_standing())

        print("==========================================")


# ==========================================
# ADVISOR
# INHERITANCE + POLYMORPHISM
# ==========================================

class Advisor(FacultyMember):

    def __init__(self, name, advisor_id, department):

        super().__init__(name, advisor_id)

        self.department = department


    def display_info(self):

        print("\nAdvisor:", self.name)
        print("ID:", self.member_id)
        print("Department:", self.department)


# ==========================================
# ACADEMIC RECORD SYSTEM
# ==========================================

class AcademicRecordSystem:

    def __init__(self):

        # All students are stored here
        self.students = {}


    # ======================================
    # ADD STUDENT
    # ======================================

    def add_student(self, name, student_id, level):

        if student_id in self.students:

            print("Student already exists!")

        else:

            student = Student(
                name,
                student_id,
                level
            )

            self.students[student_id] = student

            print("Student added successfully!")


    # ======================================
    # FIND STUDENT
    # ======================================

    def find_student(self, student_id):

        if student_id in self.students:
            return self.students[student_id]

        return None


    # ======================================
    # ADD GRADE
    # ======================================

    def add_grade(self, student_id, course, score):

        student = self.find_student(student_id)

        if student is None:

            print("Student not found!")
            return

        if course not in COURSES:

            print("Course not found!")
            return

        if score < 0 or score > 100:

            print("Score must be between 0 and 100!")
            return

        student.add_grade(course, score)

        print("Grade added successfully!")


    # ======================================
    # SAVE DATA
    # ======================================

    def save_data(self):

        file = open("students.txt", "w")

        for student_id in self.students:

            student = self.students[student_id]

            file.write(
                student.name + "|" +
                student.get_student_id() + "|" +
                student.get_level() + "\n"
            )

            for course in student.get_grades():

                info = student.get_grades()[course]

                file.write(
                    course + "|" +
                    str(info["score"]) + "|" +
                    str(info["credits"]) + "\n"
                )

            file.write("END\n")

        file.close()

        print("Data saved successfully!")


    # ======================================
    # LOAD DATA
    # ======================================

    def load_data(self):

        try:

            file = open("students.txt", "r")

        except:

            print("No saved data found!")
            return


        lines = file.readlines()

        file.close()

        i = 0

        while i < len(lines):

            if lines[i].strip() == "":
                i += 1
                continue

            student_data = lines[i].strip().split("|")

            name = student_data[0]
            student_id = student_data[1]
            level = student_data[2]

            student = Student(
                name,
                student_id,
                level
            )

            i += 1

            while i < len(lines):

                line = lines[i].strip()

                if line == "END":
                    break

                data = line.split("|")

                course = data[0]
                score = float(data[1])

                student.add_grade(course, score)

                i += 1

            self.students[student_id] = student

            i += 1

        print("Data loaded successfully!")


# ==========================================
# SHOW COURSES
# ==========================================

def show_courses():

    print("\n==========================================")
    print("AVAILABLE COURSES")
    print("==========================================")

    number = 1

    for course in COURSES:

        print(
            number,
            "-",
            course,
            "(",
            COURSES[course],
            "credits)"
        )

        number += 1

    print("==========================================")


# ==========================================
# MAIN MENU
# ==========================================

system = AcademicRecordSystem()


while True:

    print("\n")
    print("==========================================")
    print("STUDENT ACADEMIC RECORD SYSTEM")
    print("==========================================")

    print("1. Add Student")
    print("2. Add Course and Grade")
    print("3. View Transcript")
    print("4. Save Data")
    print("5. Load Data")
    print("6. Exit")

    print("==========================================")

    choice = input("Choose: ")


    # ======================================
    # ADD STUDENT
    # ======================================

    if choice == "1":

        name = input("Student name: ")
        student_id = input("Student ID: ")
        level = input("Student level: ")

        system.add_student(
            name,
            student_id,
            level
        )


    # ======================================
    # ADD GRADE
    # ======================================

    elif choice == "2":

        student_id = input(
            "Student ID: "
        )

        student = system.find_student(student_id)

        if student is None:

            print("Student not found!")

            continue


        show_courses()

        course = input(
            "Enter course name exactly: "
        )


        try:

            score = float(
                input("Enter score: ")
            )

        except:

            print("Invalid score!")

            continue

        system.add_grade(
            student_id,
            course,
            score
        )

    
    # ======================================
    # VIEW TRANSCRIPT
    # ======================================

    elif choice == "3":

        student_id = input(
            "Student ID: "
        )

        student = system.find_student(student_id)

        if student is None:

            print("Student not found!")

        else:

            student.display_info()


    # ======================================
    # SAVE
    # ======================================

    elif choice == "4":

        system.save_data()


    # ======================================
    # LOAD
    # ======================================

    elif choice == "5":

        system.load_data()


    # ======================================
    # EXIT
    # ======================================

    elif choice == "6":

        print("Goodbye!")

        break


    else:

        print(
            "Invalid choice!"
        )
        
