import random


cno = random.randrange(1,101)
userInput = int(input("Enter the number from 1 to 100 : "))



if userInput > cno:
    print("Computer no = ", cno)
    print("your no = ", userInput)
    print("your no is greater than computer no")

elif userInput < cno:
    print("Computer no = ", cno)
    print("your no = ", userInput)
    print("computer no is greater than yours")
else:
    print("Computer no = ", cno)
    print("your no = ", userInput)
    print("both are equal")

    
    
