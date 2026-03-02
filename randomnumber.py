import random

target = random.randint(1,100)

while True:
    

    userchoice = int(input("enter a random number: "))
    if(userchoice == target):
        print("Success: Corret Guess!!.....")

    elif(userchoice > target):
        print(" the guess number is big. try to guess smaller number")

    else:
        print("the guess number is smaller . try to guess big number")


print("-----------GAME OVER---------")                