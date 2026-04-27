class Employeee:
    company = "TCS,"
    name = "Ankit Yadav"
    def show(self):
        print(f"The name of the Employee is {self.name} and the salary is {self.company}")

class coder:
    language = "python"
    def printLanguage(selg):
        print(f"Out of all the language here is your language: {selg.language}")
class Programmer(Employeee, coder):
    company = " ITC infotech"
    def showLanguage(self):
        print(f"The name is {self.company} and he is good with {self.language} language")

a =Employeee()
b = Programmer()

# print(a.company, b.company)
b.show()
b.printLanguage()
b.showLanguage()