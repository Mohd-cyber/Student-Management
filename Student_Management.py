print("**** Welcome to the Student Management System ****")

class Student:
    def __init__(self, Name, course, Age, Father_name, Add, contact, Marks):
        self.name = Name
        self.course = course
        self.age = Age
        self.father_name = Father_name   # fixed typo: fahther → father
        self.address = Add
        self.contact = contact
        self.marks = Marks

    def show(self):
        grade = "A" if self.marks >= 80 else "B" if self.marks >= 60 else "C"
        print(f"""
Name       : {self.name}
Course     : {self.course}
Age        : {self.age}
Father     : {self.father_name}
Address    : {self.address}
Contact    : {self.contact}
Marks      : {self.marks}
Grade      : {grade}
        """)


students = []


Number = int(input("Enter the number of students you want to add: "))

for i in range(Number):
    print(f"\nEnter the details for Student {i+1}:")

    name        = input("  Name           : ")
    course      = input("  Course         : ")
    age         = int(input("  Age            : "))
    father_name = input("  Father's Name  : ")
    address     = input("  Address        : ")
    contact     = input("  Contact        : ")
    marks       = int(input("  Marks          : "))  

    
    obj = Student(name, course, age, father_name, address, contact, marks)
    students.append(obj)

print("\n========== ALL STUDENTS ==========")
for s in students:
    s.show()  