#Step 1
class Student:
    def __init__(self, name, grade): #method
        self.name = name   #attribute
        self.grade = grade  #attribute          

student1 = Student('vishal', 10)
print(student1.name, student1.grade)

student2 = Student('vishakha', 12)
print(student2.name, student2.grade)




#Step 2
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def students_detail(self):
        print(f"{self.name} is in class {self.grade}")

student1 = Student('vishal', 10)
student2 = Student('vishakha', 12)


student1.students_detail()
student2.students_detail()



#Step3
class Student:
    def __init__(self, name, grade, percentage):
        self.name = name
        self.grade = grade
        self.percentage = percentage

    def students_detail(self):
        print(f"{self.name} is in class {self.grade}, with {self.percentage}%")

student1 = Student('vishal', 10, 88)
student2 = Student('vishakha', 12, 79)

student1.students_detail()
student2.students_detail()



#Following are the some methods.
# Change/Modify value
print(student1. percentage)
student1.percentage = 99
print(student1.percentage)

# Delete value
print(student1.__dict__)
del student1. percentage
print(student1.__dict__)

# Delete Object
del student1
print(student1)