class Complex:
    def __init__(self, a, i):
        self.a = a
        self.i = i

    def __add__(self,s2):
        return Complex(self.a + s2.a, self.i + s2.i)
    
    def __mul__(self,s2):
        real_part = self.a * s2.a - self.i * s2.i
        imag_part = self.a * s2.i - self.i * s2.a
        return Complex(real_part, imag_part)
        
    
    def __str__(self):
        return f"{self.a} + {self.i}i" 
       
s1 = Complex(1,2)
s2 = Complex(8,6)
print(s1+s2)
print(s1*s2)