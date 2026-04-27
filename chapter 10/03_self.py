class Employee:
    language = "english"  # This is class attribute
    salary = 140000

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good night")

ankit = Employee()
ankit.language= "Javasript"  #This is an instance attribute
ankit.getInfo()
ankit.greet()
# Employee.getInfo(ankit)