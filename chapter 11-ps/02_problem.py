class Animal:
    pass

class pets(Animal):
    pass

class dog(pets):
    @staticmethod
    def bark():
        print("Bow Bow!")


d = dog()
d.bark()