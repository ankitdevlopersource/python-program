a = int(input("Enter your age: "))

# if elif else ladder
if(a>=18):
    print("you are above the age of consent")
    print("Good for you")
elif(a<0):
    print("you are entering an invalid negative age")
elif(a==0):
    print("you are entering an invalid age")

else:
    print("you are below the age of consent")
