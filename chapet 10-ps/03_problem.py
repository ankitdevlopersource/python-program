class Demo:
    a = 9

o = Demo()
print(o.a) # Print the attribute because instance attribute is not present
o.a = 0 # Instance attribute is set
print(o.a)  # Print the instance attribute because instance attribute is present
print(Demo.a) #Print class attribute