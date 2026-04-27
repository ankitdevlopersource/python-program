class Employeee:
    company = "TCS,"
    def show(self):
        print(f"The name of the Employee is {self.name} and the salary is {self.salary}")

# class Employeee:
#     company = "TCS"
#     def show(self):
#         print(f"The name of the Employee is {self.name} and the salary is {self.salary}")

    # def showLanguage(self):
    #     print(f"The name is {self.name} and he is good with {self.language} language")
class Programmer(Employeee):
    company = " ITC infotech"
    def showLanguage(self):
        print(f"The name is {self.name} and he is good with {self.language} language")

a =Employeee()
b = Programmer()

print(a.company, b.company)