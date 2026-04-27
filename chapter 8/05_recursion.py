'''
factorial(5) = 1
factorial(5) = 2 x 1
factorial(5) = 3 x 2 x 1
factorial(5) = 4 x 3 x 2 x 1
factorial(5) = 5 x 4 x 3 x 2 x 1

factorial(n) = n x n-1 X .......3x2x1
factorial(n) = n * factprial(n-1)
'''

def factorial(n):
    if(n==1 or n==0):
        return 1
    return n * factorial(n-1)


n = int(input("Enter a number: "))
print(f"The factorial of this nimber is: {factorial(n)}")