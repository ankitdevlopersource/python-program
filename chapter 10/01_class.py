class Employee:
    # name = "Ankit"
    language = "english"  # This is class attribute
    salary = 140000

ankit = Employee()
ankit.name= "Ankit yadav,"  #This is an instance attribute
print(ankit.name, ankit.language, ankit.salary)

mohit = Employee()
mohit.name = "Mohit kumar,"
print(mohit.name, mohit.language, mohit.salary)

# Here name is object attribute and salary and language and 