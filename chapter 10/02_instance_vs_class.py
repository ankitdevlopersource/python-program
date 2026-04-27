class Employee:
    # name = "Ankit"
    language = "english"  # This is class attribute
    salary = 140000

ankit = Employee()
ankit.language = "Hindi,"  #This is an instance attribute
print(ankit.language, ankit.salary)