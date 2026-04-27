class Employee:
    a = 8
    @classmethod
    def show(cls):
        print(f"The class value of a is {cls.a}")

d = Employee()
d.a = 59

d.show()