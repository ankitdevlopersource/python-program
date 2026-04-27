class Employee:
    a =1
class Programmer(Employee):
    b =15
class Manager(Programmer):
    c =14

o = Employee()
print(o.a)  # Print the a attribute
# print(o.b)  # Shows an error as there is no attribute in Employee class

o = Programmer()
print(o.a, o.b) 

o = Manager()
print(o.a, o.b, o.c) 