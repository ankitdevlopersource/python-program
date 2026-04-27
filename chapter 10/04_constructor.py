class Employee:
    language = "python"  # This is class attribute
    salary = 140000

    def __init__(self, name, salary, language): # dounder method which isautomatically called
        self.name = name
        self.salary =salary
        self.language = language
        print("I am creating an object")

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good night")

ankit = Employee("Ankit",160000, "Javascript")
print(ankit.name, ankit.salary, ankit.language)

# mohit = Employee()