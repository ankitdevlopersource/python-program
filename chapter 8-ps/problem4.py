'''
sum(1) = 1
sum(1) = 1+2
sum(1) = 1+2+3
sum(1) = 1+2+3+4
sum(1) = 1+2+3+4+5

sum(1) = 1+2+3+4+5.....+(n-1)+n
som(n) = sum(n-1)+n
'''

def sum(n):
    if(n==1):
        return 1
    return sum(n-1)+n

print(sum(5))