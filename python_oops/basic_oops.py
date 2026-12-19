class Student:

    college_name ="ABC College"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("adding new student to database")

    # method in classes 👇
    def display(self):
        print("name:",self.name )
        print("marks:",self.marks)
        # 👆

    @staticmethod
    def hello():
        print("hello")
        # 👆this is kind of decorater function in python


class Calculator:
    def add(self,a,b):
        return a+b


s1 = Student("Shreyas", 100)
s1.display()
s2 = Student("Swapnil", 98)
s2.display()
s3 = Student("ram ", 90)
s3.display()

s4 = Calculator()

result =s4.add(20,30)
print(result)

print(s1.college_name)





