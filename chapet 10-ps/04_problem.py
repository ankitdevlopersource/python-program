class Calculator:
    def __init__(self, n):
        self.n = n

    def square(self):
        print(f"The square is {self.n*self.n}")
    def cube(self):
        print(f"The square is {self.n*self.n*self.n}")
    def squareroot(self):
        print(f"The square is {self.n**1/2}")

    @staticmethod
    def world():
        print("Hello world")

a = Calculator(11)
a.world()
a.square()
a.cube()
a.squareroot()