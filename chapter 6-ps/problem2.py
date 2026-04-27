marks1 = int(input("Enter marks 1: "))
marks2 = int(input("Enter marks 2: "))
marks3 = int(input("Enter marks 3: "))
marks4 = int(input("Enter marks 4: "))
marks5 = int(input("Enter marks 5: "))

#Check for total percentage
total_percentage = 100*(marks1+marks2+marks3+marks4+marks5)/500

if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33 and marks4>=33 and marks5>=33):
    print("you are pass", total_percentage)
    print("Good luck")
else:
    print("you failed, try again next year!")