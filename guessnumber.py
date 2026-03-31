#Guess the number project

import random

target=random.randint(1,1000)

while True:
    userChoice=input("Guess the Target or Quit(Q):")
    if(userChoice=="Q"):
        break
    userChoice=int(userChoice)
    if(userChoice==target):
        print("Suess: Correct Guess..!!")
        break
    elif(userChoice<target):
        print("Your number was too small,Take a bigger guess..")

    else:
        print("Your number was too big,Take a smaller guess..")

print("----GAME OVER----")