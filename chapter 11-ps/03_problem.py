class Employee:
    salary = int(588)
    increment = int(78)
    @property
    def salaryAfterIncreament(self):
        return (self.salary + self.salary * (self.increment/100))


    @salaryAfterIncreament.setter
    def increament(self, salary):
        self.increament = ((salary/self.salary)-1)*100

e = Employee()
# print(e.salaryAfterIncreament)
# e.increament = 10
e.salaryAfterIncreament = 254.5
print(e.increament)
