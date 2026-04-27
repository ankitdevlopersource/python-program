class Employee:
    a = 8
    @classmethod
    def show(cls):
        print(f"The class value of a is {cls.a}")

    @property
    def name(self):
        return f"{self.ename} {self.lname}"
    
    @name.setter
    def name(self, value):
        self.ename =value.split(" ")[0]
        self.lname =value.split(" ")[1]

d = Employee()
d.a = 59
d.name = "Ankit Yadav"
print(d.ename, d.lname)
d.show()