#Create student class.
class Student:
    def display(self):
        print("Name: vishal")
        print("Age: 22")
s = Student()
s.display()        


#Student name and age
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print(self.name, self.age)
s = Student("Krishna", 23)
s.display()            


##Student using constructori
class Student:
    def __init__(self, name):
        self.name = name
s = Student("vishal")
print(s.name)        
