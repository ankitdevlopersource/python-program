class Employee:
    def __init__(self):
        print("Constructer of Employee")
    a =1
class Programmer(Employee):
    def __init__(self):
        print("Constructer of Programmer")
    b =15
class Manager(Programmer):
    def __init__(self):
        super().__init__()
        print("Constructer of Manager")
    c =14

o = Employee()
print(o.a)  # Print the a attribute

o = Programmer()
print(o.a, o.b) 

o = Manager()
print(o.a, o.b, o.c) 