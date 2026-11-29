#Step 4: Variable linked with object.
class Student:
    def __init__(self, name, grade, percentage, team):
        self.name = name
        self.grade = grade
        self.percentage = percentage
        self.team =team

    def students_detail(self):
        print(f"{self.name} is in class {self.grade}, with {self.percentage} and is in team {self.team}")

team1 = 'A'
team2 = 'B'

student1 = Student('vishal', 10, 88, team1)
student2 = Student('vishakha', 12, 79, team2)

student1.students_detail()
student2.students_detail()


#Features/Steps of oops
#1.Abstraction
# Hiding unnecesary details from user through class , methods.
class Student:
    def __init__(self, name, grade, percentage):
        self.name = name
        self.grade = grade
        self.percentage = percentage

    def students_detail(self):
        print(f"{self.name} is in class {self.grade}, with {self.percentage}")

student1 = Student('vishal', 10, 88+3) #Hidden from users like +3 add here 
student2 = Student('vishakha', 12, 79+2)

student1.students_detail()
student2.students_detail()

#2.Encapsulation
# Restrict access to certain attribute or methods to protect data and enforce controlled access.
class Student:
    def __init__(self, name, grade, percentage):
        self.name = name
        self.grade = grade
        self.__percentage = percentage  # double underscore limit access

    def get_percentage(self):
        return self.__percentage
    
    def students_detail(self):
        print(f"{self.name} is in class {self.grade}, with {self.percentage}")

student1 = Student('vishal', 10, 88)  
student2 = Student('vishakha', 12, 79)

print(student1.get_percentage())
print(student2.get_percentage())


#3.Inheritance
# Allows one class (child) to reuse the property and methods of another class (parent).

#Parent Class
class Student:
    def __init__(self, name, grade, percentage):
        self.name = name
        self.grade = grade
        self.percentage = percentage

    def students_detail(self):
        print(f"{self.name} is in class {self.grade}, with {self.percentage}")

student1 = Student('vishal', 10, 88)
student2 = Student('vishakha', 12, 79)

#Child Class
class GraduateStudent(Student): # Graduatestudent (child class) inherits prop and methods of Student(parent class)
    def  __init__(self, name, grade, percentage, stream): # Old Parameters from parent class and new parameters in child class
        super().__init__(name, grade, percentage)  #super call parent class init(initilizer)
        self.stream = stream  #New attribute in child class

Grad_student1 = GraduateStudent("keshav", 12, 95, "PCM")
print(Grad_student1.stream)








#4.Polymorphism