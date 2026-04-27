#Define a python class pesron with instance object variables name and age. set instance object variables in __init__() method. Also define show medhod to display name and age of a person.
class Person:
    #method
    def __init__(self):
        self.age = 21                   # instance variable for age and name
        self.name = 'Ankit yadav'

    def show(self):

        print('Name of Person: ', self.name)
        print('Age of Person: ',self.age)

#create object
p1 = Person()
p1.show()

